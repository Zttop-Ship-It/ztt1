"""Export four reusable prompt formats from a versioned profile and task."""
import argparse
import json
import re
from pathlib import Path

MODULES = "A1 B1 B2 B3 B4 C1 C2 C3 C4 D1 E1 E2 E3".split()
CONTENT = "character environment narrative mood".split()
PLACEHOLDER = re.compile(r"\{\{.*?\}\}|〔[^〕]+〕")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bilingual(value, location, ready=False):
    require(isinstance(value, dict) and set(value) == {"zh", "en"},
            f"{location} 必须同时含 zh 和 en")
    for language, text in value.items():
        require(isinstance(text, str) and text.strip(),
                f"{location}.{language} 为空")
        require(not ready or not PLACEHOLDER.search(text),
                f"{location}.{language} 含未填写的占位符")


def validate_profile(profile):
    require(profile["status"] in {"draft", "provisional", "validated"}, "档案状态无效")
    require(set(profile["modules"]) == set(MODULES), "十三项观察记录不齐")
    require(all(isinstance(profile[key], str) and profile[key].strip()
                and not PLACEHOLDER.search(profile[key]) for key in ("style_id", "version")),
            "风格 ID 和版本必须填写")
    bilingual(profile["identity"], "identity", ready=True)
    references = profile["references"]
    reference_ids = {ref["id"] for ref in references}
    require(reference_ids and len(reference_ids) == len(references), "参考记录为空或 ID 重复")
    if profile["status"] == "validated":
        require(profile.get("validation_scope"), "已验证档案需注明实际验证范围")
    rules = profile["rules"]
    ids = [rule["id"] for rule in rules]
    require(all(isinstance(key, str) and key.strip() for key in ids)
            and len(ids) == len(set(ids)), "规则 ID 为空或重复")
    require(any(rule["kind"] == "core" for rule in rules), "缺少风格核心")
    for rule in rules:
        key = rule["id"]
        require(rule["module"] in MODULES, f"{key} 模块无效")
        require(rule["kind"] in {"core", "conditional"}, f"{key} 类型无效")
        require(type(rule["required"]) is bool, f"{key} 优先级应为布尔值")
        require(rule["kind"] != "core" or rule["required"], f"{key} 核心规则必须保留")
        bilingual(rule["rule"], key, ready=True)
        require(isinstance(rule["evidence"], list) and rule["evidence"], f"{key} 缺少证据")
        require(all(item["reference_id"] in reference_ids for item in rule["evidence"]),
                f"{key} 引用了未登记的参考")
        require(isinstance(rule["check"], str) and rule["check"].strip(), f"{key} 无验收办法")
        if rule["kind"] == "conditional":
            bilingual(rule["condition"], f"{key} 条件", ready=True)


def validate_task(profile, task):
    require(task["style_ref"] == {"id": profile["style_id"], "version": profile["version"]},
            "任务引用的风格 ID 或版本不匹配")
    require(task["export_status"] == "ready", "任务未达到导出就绪状态")
    require(isinstance(task["task_id"], str) and task["task_id"].strip()
            and not PLACEHOLDER.search(task["task_id"]), "任务 ID 必须填写")
    require(set(task["content"]) == set(CONTENT), "主题内容字段不齐或含未识别字段")
    for field, value in task["content"].items():
        bilingual(value, field, ready=True)

    items = task["applications"]
    decisions = {entry["id"]: entry for entry in items}
    require(len(decisions) == len(items)
            and set(decisions) == {rule["id"] for rule in profile["rules"]},
            "应用记录必须逐条覆盖档案规则且 ID 不重复")
    for rule in profile["rules"]:
        key = rule["id"]
        item = decisions[key]
        state = item["status"]
        require(state in {"applied", "not_applicable", "pending", "conflict"}, f"{key} 状态无效")
        if state == "applied":
            bilingual(item["text"], key, ready=True)
            continue
        require(isinstance(item["reason"], str) and item["reason"].strip(), f"{key} 缺少原因")
        require(rule["kind"] != "core", f"{key} 核心规则未映射")
        require(not rule["required"] or state == "not_applicable", f"{key} 必须规则未解决")

    spec = task["spec"]
    require(isinstance(spec["aspect_ratio"], str) and re.fullmatch(r"[1-9]\d*:[1-9]\d*", spec["aspect_ratio"]),
            "画幅应形如 4:5")
    require(type(spec["image_count"]) is int and spec["image_count"] > 0, "张数必须为正整数")
    require(type(spec["separate_images"]) is bool, "独立输出应为布尔值")
    bilingual(spec["composition"], "composition", ready=True)
    require(isinstance(spec["exact_text"], list)
            and all(isinstance(t, str) and t.strip() and not PLACEHOLDER.search(t)
                    for t in spec["exact_text"]), "准确文案必须是已填写的文本数组")
    for field in ("locked_requirements", "negative_constraints"):
        require(isinstance(spec[field], list), f"{field} 必须为数组")
        for value in spec[field]:
            bilingual(value, field, ready=True)
    return decisions


def prompts(profile, task, decisions, language):
    template = task is None
    selected = []
    for rule in profile["rules"]:
        if not template and decisions[rule["id"]]["status"] != "applied":
            continue
        instruction = rule["rule"][language]
        if template and rule["kind"] == "conditional":
            condition = rule["condition"][language]
            instruction = f"{'仅在以下条件成立时应用' if language == 'zh' else 'Apply only when'} ({condition}). {instruction}"
        if not template:
            instruction += " " + decisions[rule["id"]]["text"][language]
        selected.append({"id": rule["id"], "required": rule["required"], "instruction": instruction})

    if template:
        labels = {
            "character": ("主体、数量、动作", "subject, count, and action"),
            "environment": ("场景及空间关系", "setting and spatial relationships"),
            "narrative": ("观看路径和张力", "visual path and tension"),
            "mood": ("情绪及可见表现", "mood and visible treatment"),
        }
        index = 0 if language == "zh" else 1
        content = {key: "{{" + pair[index] + "}}" for key, pair in labels.items()}
        technical = {
            "composition": "{{构图与媒介}}" if language == "zh" else "{{composition and medium}}",
            "aspect_ratio": None, "image_count": None, "separate_images": None,
            "exact_text": [], "locked_requirements": [], "negative_constraints": [],
        }
    else:
        content = {key: task["content"][key][language] for key in CONTENT}
        spec = task["spec"]
        technical = {key: spec[key] for key in ("aspect_ratio", "image_count", "separate_images", "exact_text")}
        technical["composition"] = spec["composition"][language]
        for key in ("locked_requirements", "negative_constraints"):
            technical[key] = [value[language] for value in spec[key]]
    return {
        "style": {
            "style_id": profile["style_id"], "version": profile["version"],
            "identity": profile["identity"][language], "rules": selected,
        },
        **content,
        "technical": technical,
    }


def text_prompts(zh, template):
    spec = zh["technical"]
    if template:
        output = "填写〔画幅〕和〔张数〕，明确是否独立输出。只渲染〔准确文案，如有〕。补填〔项目锁定及必要排除项，如有〕。"
    else:
        output = f"画幅 {spec['aspect_ratio']}，输出 {spec['image_count']} 张。"
        if spec["separate_images"]:
            output += "逐张独立输出。"
        if spec["exact_text"]:
            output += "指定文字为" + "、".join(f"「{t}」" for t in spec["exact_text"]) + "。"
        if spec["locked_requirements"]:
            output += "必须保持" + "；".join(spec["locked_requirements"]) + "。"
        if spec["negative_constraints"]:
            output += "避免" + "；".join(spec["negative_constraints"]) + "。"
    rules = zh["style"]["rules"]
    short_rules = " ".join(rule["instruction"] for rule in rules if template or rule["required"])
    all_rules = " ".join(rule["instruction"] for rule in rules)
    introduction = "先填主题及规格，再确认条件规则适用性。\n\n" if template else ""
    short = f"{introduction}{zh['character']} {zh['environment']} {short_rules} {spec['composition']} {output}"
    full = (
        f"{introduction}{zh['character']} {zh['environment']}\n\n"
        f"{zh['style']['identity']} {all_rules}\n\n"
        f"{spec['composition']} {zh['narrative']} {zh['mood']}\n\n{output}"
    )
    return short.strip() + "\n", full.strip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, required=True)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--task", type=Path)
    source.add_argument("--template", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        profile = json.loads(args.profile.read_text(encoding="utf-8"))
        validate_profile(profile)
        task = json.loads(args.task.read_text(encoding="utf-8")) if args.task else None
        decisions = validate_task(profile, task) if args.task else None
        zh = prompts(profile, task, decisions, "zh")
        en = prompts(profile, task, decisions, "en")
        short, full = text_prompts(zh, args.template)
        args.output.mkdir(parents=True, exist_ok=True)
        for name, data in (("prompt.zh.json", zh), ("prompt.en.json", en)):
            (args.output / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (args.output / "prompt.zh.short.txt").write_text(short, encoding="utf-8")
        (args.output / "prompt.zh.full.txt").write_text(full, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"导出失败 · {error}\n")


if __name__ == "__main__":
    main()

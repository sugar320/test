"""
算子名称: 数据集发布算子
算子描述: 接收解析记录ID，将数据集发布到挂载的文件系统目录
入参:
  - PARSE_RECORD_ID: 解析记录ID（通过环境变量注入）
  - PUBLISH_DIR:     发布目标目录，默认 /mnt/datasets/published（通过环境变量注入）
出参:
  - /tmp/publish_path.txt: 实际发布路径
"""

import os
import sys
import datetime

# 读取环境变量
label = os.environ.get("LABEL", "").strip()
print(f"[INFO] 标签: {label}", flush=True)

# ── 读取入参 ──────────────────────────────────────────────
parse_record_id = os.environ.get("PARSE_RECORD_ID", "").strip()
publish_dir     = os.environ.get("OUTPUT_MOUNT_PATH", "/data/output").strip()


if not parse_record_id:
    print("[ERROR] 缺少必要参数: PARSE_RECORD_ID", flush=True)
    sys.exit(1)

# ── 执行发布逻辑 ──────────────────────────────────────────
timestamp    = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
publish_path = os.path.join(publish_dir, parse_record_id)

print(f"[INFO] 开始发布数据集, parse_record_id={parse_record_id}", flush=True)
print(f"[INFO] 目标发布目录: {publish_dir}", flush=True)

# 创建发布目录（挂载点下的子目录）
os.makedirs(publish_path, exist_ok=True)
print(f"[INFO] 已创建发布目录: {publish_path}", flush=True)

# 写入发布元信息文件
meta_file = os.path.join(publish_path, "publish_meta.txt")
with open(meta_file, "w") as f:
    f.write(f"parse_record_id={parse_record_id}\n")
    f.write(f"publish_time={timestamp}\n")
    f.write(f"publish_path={publish_path}\n")
    f.write(f"status=published\n")

print(f"[INFO] 已写入发布元信息: {meta_file}", flush=True)
print(f"[INFO] 数据集发布完成", flush=True)

# ── 写出参到文件 ──────────────────────────────────────────
output_path = "/tmp/publish_path.txt"
with open(output_path, "w") as f:
    f.write(publish_path)

print(f"[OUTPUT] publish_path={publish_path}", flush=True)
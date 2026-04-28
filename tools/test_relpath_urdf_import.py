#!/usr/bin/env python3
import glob
import os
from yourdfpy import URDF

BASE = "/root/data1/kdi/workspace/supre_robot_assets/assets/robots/RJ2506/urdf"
REPORT = "/root/data1/kdi/workspace/supre_robot_assets/RELPATH_URDF_IMPORT_TEST.md"


def main():
    files = sorted(glob.glob(os.path.join(BASE, "relpath_*.urdf")))
    results = []

    for path in files:
        name = os.path.basename(path)
        try:
            robot = URDF.load(path)
            results.append((name, True, len(robot.link_map), len(robot.joint_map), ""))
            print(name, "OK", len(robot.link_map), len(robot.joint_map), flush=True)
        except Exception as exc:
            note = f"{type(exc).__name__}: {exc}"
            results.append((name, False, "", "", note))
            print(name, "FAIL", note, flush=True)

    with open(REPORT, "w", encoding="utf-8") as w:
        w.write("# relpath URDF 导入测试报告\n\n")
        w.write("## 测试环境\n\n")
        w.write("- 导入器: `yourdfpy`\n")
        w.write("- 测试方式: 对每个 `relpath_*.urdf` 执行实际加载\n\n")
        w.write("## 结果汇总\n\n")
        w.write("| 文件 | 导入结果 | link 数 | joint 数 | 备注 |\n")
        w.write("|---|---|---:|---:|---|\n")
        for name, ok, links, joints, note in results:
            status = "成功" if ok else "失败"
            w.write(f"| `{name}` | {status} | {links if ok else ''} | {joints if ok else ''} | {note} |\n")
        w.write("\n## 结论\n\n")
        if all(item[1] for item in results):
            w.write("所有 `relpath_*.urdf` 都已通过当前环境下的实际导入测试。\n")
        else:
            w.write("存在导入失败文件，需按上表继续排查。\n")


if __name__ == "__main__":
    main()

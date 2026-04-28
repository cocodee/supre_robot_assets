# relpath URDF 导入测试报告

## 测试环境

- 导入器: `yourdfpy`
- 测试方式: 对每个 `relpath_*.urdf` 执行实际加载

## 结果汇总

| 文件 | 导入结果 | link 数 | joint 数 | 备注 |
|---|---|---:|---:|---|
| `relpath_RJ2506.urdf` | 成功 | 32 | 31 |  |
| `relpath_RJ2506_fixed.urdf` | 成功 | 32 | 31 |  |
| `relpath_RJ2506_ik.urdf` | 成功 | 15 | 14 |  |
| `relpath_RJ2506_leftarm_only.urdf` | 成功 | 32 | 31 |  |
| `relpath_RJ2506_leftarm_only_ik.urdf` | 成功 | 15 | 14 |  |
| `relpath_RJ2506_leftarm_only_noagv.urdf` | 成功 | 25 | 24 |  |
| `relpath_RJ2506_leftarm_only_noagv_floor.urdf` | 成功 | 26 | 25 |  |
| `relpath_RJ2506_leftarm_only_nobody.urdf` | 成功 | 23 | 22 |  |
| `relpath_RJ2506_leftarm_panda_hand.urdf` | 成功 | 26 | 25 |  |

## 结论

所有 `relpath_*.urdf` 都已通过当前环境下的实际导入测试。

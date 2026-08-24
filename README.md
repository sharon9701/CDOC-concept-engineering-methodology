# CDOC 概念工程方法论

当前版本：**v2.0.0**

这是一个可直接复制到 Codex skills 目录的 CDOC 概念工程技能包，基于用户提供的内部讲义与方法论文档整理。

## 使用方式

将本仓库目录复制或克隆为以下目录：

```text
$CODEX_HOME/skills/cdoc-concept-engineering-methodology/
```

确认该目录下存在 `SKILL.md`、`references/`、`assets/templates/` 和 `agents/openai.yaml`，然后重新加载 Codex skills。

## 能力范围

技能覆盖 7 个阶段：

1. 产品来源与机会分析
2. 产品定位
3. 初始概念创建与初筛
4. 概念访谈（验证与发现）
5. VOC 转译与第二次筛选
6. 扩大访谈与定量概念测试
7. 最终概念确定与产品组合

它不替代工程规格、量产管理、正式统计分析或医疗健康结论。

## 目录

- `SKILL.md`：给 Codex 的触发语义、工作流、阶段门和输出契约
- `references/`：按阶段加载的 CDOC 方法说明
- `assets/templates/`：定位、使用地图、研究计划、访谈、概念卡和筛选模板
- `scripts/validate_package.py`：检查资源引用、frontmatter 和 CSV 列数
- `agents/openai.yaml`：Codex 技能列表与默认提示配置

## 校验

```bash
python3 scripts/validate_package.py .
```

原始内部讲义和私有飞书页面不随仓库分发。市场、竞品和用户研究结论必须由项目使用者提供并记录来源，不得把模板示例或案例数字当作当前项目事实。

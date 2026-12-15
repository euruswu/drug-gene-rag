# Drug–Gene Relationship Inference

基于 PubMed 和 GLM 的癌症药物–基因关系推断系统，使用 Python 复现论文 *Inferring Drug–Gene Relationships in Cancer Using Literature-Augmented Large Language Models*（2025）的核心功能。

## 1. 项目功能

输入基因名称、药物名称及可选的癌症类型，系统自动检索相关医学文献，并调用智谱大模型进行关系推断，输出关系分类、置信度、解释、文献总结及参考文献 PMID。

## 2. 实现原理

本项目采用检索增强生成（Retrieval-Augmented Generation, RAG）流程：

1. **Retrieval**：通过 NCBI ESearch API 按相关性检索 PubMed 文献，获取最多 10 篇论文的 PMID，再通过 EFetch API 获取摘要。
2. **Augmentation**：将基因、药物、癌症类型及检索到的文献摘要组合为 Prompt。
3. **Generation**：调用 GLM-5.4 API，根据文献推断药物与基因产物的直接靶向关系，输出 JSON 格式的文本。

关系分类为 `Target`、`Non-target` 和 `Undetermined`。

## 3. 项目结构

```text
drug-gene-rag/
├── main.py           # 大模型调用、Prompt 构造及主程序
├── pubmed.py         # PubMed 文献检索与摘要获取
├── .env              # API 密钥（本地配置，不提交）
├── .gitignore        # Git 忽略规则
├── requirements.txt  # Python 依赖
└── README.md         # 项目说明
```

## 4. 环境配置

开发环境：Python 3.11.18、Conda 环境。使用云端 API 进行推理，无需本地 GPU。

安装依赖：

```bash
python -m pip install -r requirements.txt
```

在项目根目录创建 `.env` 文件，填入各自的 API Key：

```dotenv
ZHIPU_API_KEY=your_zhipu_api_key
NCBI_API_KEY=your_ncbi_api_key
```

API Key 获取平台：
- 智谱 BigModel：https://open.bigmodel.cn/
- NCBI：https://www.ncbi.nlm.nih.gov/account/

## 5. 运行方法

在项目根目录执行：

```bash
python main.py
```

输入示例：

```text
Gene: CDK4
Drug: palbociclib
Cancer type (optional): breast cancer
```

癌症类型可留空，默认使用 `cancer`。

输出字段：

| 字段 | 含义 |
| --- | --- |
| Inference | 关系分类 |
| Confidence | 模型给出的置信度 |
| Explanation | 推断依据 |
| Summary | 相关文献总结 |
| References | 参考文献 PMID 列表 |

也可以执行 `python pubmed.py` 单独测试文献检索功能。

## 6. 测试结果

使用原论文中的四个示例进行端到端功能测试：

| Gene | Drug | Cancer type | 论文分类 | 本项目分类 | Confidence |
| --- | --- | --- | --- | --- | --- |
| CDK4 | Palbociclib | Breast cancer | Target | Target | Very High |
| BRCA2 | Metformin | Breast cancer | Non-target | Non-target | High |
| TOP2B | CX-5461 | Cancer | Target | Target | High |
| CDK11 | OTS964 | Cancer | Target | Target | High |

四个示例的关系分类均与原论文一致（4/4）。

## 7. 复现范围

原论文使用 R 语言实现系统，并以 GPT-4o 为主要模型，同时探索摘要级和句子级检索。本项目使用 Python、PubMed 摘要级检索及 GLM-5.4，完成核心推断流程的功能复现，未复现原论文的完整数据集评估、LitSense 句子检索及交互网络可视化。

当前模型输出为 JSON 格式文本，尚未进行严格的 JSON 解析、置信度枚举约束及引用逐条核验。置信度为模型自报值，非校准概率。由于文献数据库实时更新且模型输出存在变化，重复运行的详细结果可能不同。

常见问题：若出现 `ModuleNotFoundError`，检查是否激活正确环境并安装依赖；若 API 返回认证错误或额度错误，检查 `.env` 中的密钥及平台资源额度；若请求超时，检查网络连接后重试。

## 8. 参考文献

Lai, Y.-J., Wang, L.-J., et al. (2025). Inferring Drug–Gene Relationships in Cancer Using Literature-Augmented Large Language Models. *Cancer Research Communications*, 5(4). https://doi.org/10.1158/2767-9764.CRC-25-0030

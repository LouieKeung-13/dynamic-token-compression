# 经管科研定制数据流水线 · 标准化交接协议模板

> 版本：v1.0 | 日期：2026-06-12

---

## 输出纪律

- **详细数据 → 写入文件**：`reports/{project}/xxx.md`
- **对话里 → 只放摘要 + 关键数字 + 文件路径**
- **需要看细节 → 姜姜说"看 xxx 报告"，我再去读文件展开**

科研流水线涉及大量 SQL 查询结果、PDF/docx 全文内容，全部贴对话会快速耗尽 context。对话只放结论和路径，文件完整保留随时可查。

---

## 协议总结构

所有工位之间的交接遵循以下 JSON 格式：

```json
{
  "header": {
    "project_id": "ESD-{YYYYMMDD}-{序号}",
    "from_agent": "{上游agent_id}",
    "to_agent": "{下游agent_id}",
    "pipeline": "research_data_customization",
    "timestamp": "ISO-8601时间戳",
    "quality_gate": "PASS | WARNING | BLOCK",
    "version": "1.0"
  },
  "deliverables": {
    "main_output": "主输出文件路径",
    "supporting_files": ["子文件路径1", "子文件路径2"]
  },
  "metadata": { ... },
  "constraints": { ... }
}
```

---

## 关键交接点模板

### 交接点 0 → 1（需求 → 采集）

```json
{
  "header": {
    "project_id": "ESD-{YYYYMMDD}-{序号}",
    "from_agent": "research_intake",
    "to_agent": "peeler",
    "pipeline": "research_data_customization",
    "timestamp": "ISO-8601",
    "quality_gate": "PASS",
    "version": "1.0"
  },
  "deliverables": {
    "main_output": "requirements/{项目编号}_spec.md",
    "supporting_files": []
  },
  "metadata": {
    "client_type": "硕士/博士/教授/企业/咨询",
    "research_question": "精确描述的研究问题",
    "data_sources": [
      {
        "type": "customer/public/api/scraper",
        "priority": "P0/P1/P2/P3",
        "description": "描述"
      }
    ],
    "data_requirements": {
      "sample_size_estimate": 500,
      "fields": ["field1", "field2", "field3"]
    },
    "analysis_method": "多元线性回归/ANOVA/面板数据等",
    "pipeline_routing": {
      "business_branch": false,
      "academic_branch": true,
      "depth": "简单/中等/复杂"
    }
  },
  "constraints": {
    "format": "APA 7th",
    "delivery_types": ["报告PDF", "原始数据CSV", "分析代码"],
    "modifications": 2,
    "data_sensitivity": "A/B/C",
    "needs_anonymization": false
  }
}
```

### 交接点 1 → 合规（采集 → 合规检查）

```json
{
  "header": {
    "project_id": "ESD-{YYYYMMDD}-{序号}",
    "from_agent": "peeler",
    "to_agent": "quant",
    "pipeline": "research_data_customization",
    "timestamp": "ISO-8601",
    "quality_gate": "PASS",
    "version": "1.0"
  },
  "deliverables": {
    "main_output": "dossier/{项目编号}_dossier.json",
    "supporting_files": [
      "data/{项目编号}/raw_01.csv",
      "data/{项目编号}/raw_02.csv"
    ]
  },
  "metadata": {
    "data_sources": [
      {
        "source_type": "api/scraper/manual/customer",
        "source_name": "来源名称",
        "url": "https://...",
        "collected_at": "ISO-8601",
        "sample_count": 1234,
        "fields": ["var1", "var2"],
        "quality_score": 0.92,
        "missing_pct": 0.03
      }
    ],
    "quality_report": {
      "total_records": 12345,
      "null_pct": 0.03,
      "duplicate_pct": 0.01,
      "anomaly_flags": 12
    },
    "data_dictionary": {
      "var1": {"type": "numeric", "unit": "亿元", "description": "市场规模"}
    }
  },
  "constraints": {
    "format": "APA 7th",
    "analysis_method": "多元线性回归"
  }
}
```

### 交接点 合规 → 2（合规通过 → 清洗）

```json
{
  "header": {
    "project_id": "ESD-{YYYYMMDD}-{序号}",
    "from_agent": "quant",
    "to_agent": "jupyter",
    "pipeline": "research_data_customization",
    "timestamp": "ISO-8601",
    "quality_gate": "PASS",
    "mode": "stats",
    "version": "1.0"
  },
  "deliverables": {
    "main_output": "dossier/{项目编号}_dossier.json",
    "supporting_files": ["data/{项目编号}/*.csv"]
  },
  "metadata": {
    "compliance_report": {
      "overall_status": "PASS|WARNING|BLOCK",
      "results": {
        "pii": {"status": "PASS", "details": "..."},
        "deduplication": {"status": "PASS", "details": "..."},
        "copyright": {"status": "PASS", "details": "..."},
        "robots": {"status": "PASS", "details": "..."}
      },
      "recommendations": ["建议对手机号字段匿名化"]
    },
    "data_dictionary": { /* 完整数据字典 */ },
    "dataset_stats": {
      "total_records": 12345,
      "fields": ["var1", "var2"],
      "missing_pct": 0.03
    }
  },
  "constraints": {
    "format": "APA 7th",
    "analysis_method": "多元线性回归",
    "delivery_types": ["报告PDF", "原始数据CSV", "分析代码"]
  }
}
```

### 交接点 2 → 3（清洗 → 分析）

```json
{
  "header": {
    "project_id": "ESD-{YYYYMMDD}-{序号}",
    "from_agent": "jupyter",
    "to_agent": "mckinsey/khazix",
    "pipeline": "research_data_customization",
    "timestamp": "ISO-8601",
    "quality_gate": "PASS",
    "mode": "stats",
    "version": "1.0"
  },
  "deliverables": {
    "main_output": "data/{项目编号}/cleaned_data.csv",
    "supporting_files": [
      "code/{项目编号}/cleaning_pipeline.ipynb",
      "logs/{项目编号}/cleaning_log.md"
    ]
  },
  "metadata": {
    "process_log": {
      "steps": [
        {"step": 1, "action": "format_date", "details": "统一为YYYY-MM-DD"},
        {"step": 2, "action": "handle_missing", "details": "KNN插补"},
        {"step": 3, "action": "outlier_removal", "details": "IQR法,移除12条"}
      ]
    },
    "dataset_stats": {
      "rows": 1234,
      "columns": 45,
      "null_after_clean": 23,
      "null_pct_after": 0.004
    },
    "data_dictionary": { /* 完整数据字典 */ }
  },
  "constraints": {
    "format": "APA 7th",
    "analysis_method": "多元线性回归",
    "delivery_types": ["报告PDF", "原始数据CSV", "分析代码"]
  }
}
```

### 交接点 3 → 4（分析 → 报告）

```json
{
  "header": {
    "project_id": "ESD-{YYYYMMDD}-{序号}",
    "from_agent": "jupyter",
    "to_agent": "compiler",
    "pipeline": "research_data_customization",
    "timestamp": "ISO-8601",
    "quality_gate": "PASS",
    "version": "1.0"
  },
  "deliverables": {
    "main_output": "analysis/{项目编号}_results.md",
    "supporting_files": [
      "analysis/{项目编号}/charts/*.png",
      "code/{项目编号}/analysis_model.ipynb"
    ]
  },
  "metadata": {
    "analysis_results": {
      "method": "多元线性回归",
      "sample_size": 500,
      "r_squared": 0.45,
      "significant_variables": ["var1 (p<0.01)", "var2 (p<0.05)"],
      "model_fit": {"F": 45.6, "p_value": 0.001}
    }
  },
  "constraints": {
    "format": "APA 7th",
    "delivery_types": ["报告PDF", "原始数据CSV", "分析代码", "PPT"]
  }
}
```

### 交接点 4 → 5（报告 → 交付）

```json
{
  "header": {
    "project_id": "ESD-{YYYYMMDD}-{序号}",
    "from_agent": "compiler",
    "to_agent": "yalin",
    "pipeline": "research_data_customization",
    "timestamp": "ISO-8601",
    "quality_gate": "PASS",
    "version": "1.0"
  },
  "deliverables": {
    "main_output": "deliverables/{项目编号}_report_final.pdf",
    "supporting_files": [
      "deliverables/{项目编号}_code.tar.gz",
      "deliverables/{项目编号}_data.tar.gz",
      "deliverables/{项目编号}_charts/*.png",
      "compliance/{项目编号}_compliance.json"
    ]
  },
  "metadata": {
    "report_info": {
      "title": "{研究问题}",
      "page_count": 25,
      "word_count": 8000,
      "charts_count": 12,
      "references_count": 35
    },
    "compliance_status": "PASS",
    "quality_check": {
      "logic_consistency": "PASS",
      "format_consistency": "PASS",
      "data_accuracy": "PASS",
      "reproducibility": "PASS"
    }
  }
}
```

---

## 使用规则

1. 每个工位完成工作后，必须按此格式生成交接协议
2. `header` 是下游 agent 必须读取的字段
3. `deliverables` 告诉下游 agent 去哪里找输入文件
4. `metadata` 包含工作成果的关键信息（下游 agent 据此决定怎么做）
5. `constraints` 让工位 0 的要求一路透传到工位 4
6. `quality_gate` 允许下游对上游质量做判断，不合格可 BLOCK
7. 所有文件路径使用相对路径，以项目目录为根

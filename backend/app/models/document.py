# 知识库数据结构

from dataclasses import dataclass
from typing import Dict

@dataclass
class Document:
    id: str # 文档唯一标识（字符串）
    text: str # 文档正文内容
    metadata: Dict # 元数据（字典，存来源、时间、标签等额外信息）
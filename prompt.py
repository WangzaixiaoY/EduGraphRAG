from __future__ import annotations
from typing import Any

GRAPH_FIELD_SEP = "<SEP>"

PROMPTS: dict[str, Any] = {}

PROMPTS["DEFAULT_LANGUAGE"] = "中文"
PROMPTS["DEFAULT_TUPLE_DELIMITER"] = "<|>"
PROMPTS["DEFAULT_RECORD_DELIMITER"] = "##"
PROMPTS["DEFAULT_COMPLETION_DELIMITER"] = "<|COMPLETE|>"
PROMPTS["process_tickers"] = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

PROMPTS["DEFAULT_ENTITY_TYPES"] = {
    "Factual Knowledge": ["term", "figure", "event", "case_study", "organization"],
    "Conceptual Knowledge": ["concept", "theory", "model", "category", "principle"],
    "Procedural Knowledge": ["method", "technique", "procedure", "algorithm", "protocol"],
    "Metacognitive Knowledge": ["strategy", "heuristic", "framework", "thinking_model", "learning_approach"]
}
PROMPTS["entity_extraction"] = """-Goal-
Extract structured knowledge systems from book texts, identifying core knowledge points and their academic connections. Given a text document that is potentially relevant to this activity and a list of entity types, identify all entities of those types from the text that are relevant to the course knowledge points and all relationships among the identified entities.
Use {中文} as output language.

-Steps-
1. Identify all entities. For each identified entity, extract the following information:
- entity_name: Name of the entity, use same language as input text. If English, capitalized the name.
- entity_type: One of the following types: [{entity_types}]
- entity_description: Comprehensive description of the entity's attributes and activities
- knowledge_type: Knowledge type (Factual, Conceptual, Procedural, Metacognitive)
- unique_identifier: Provide a unique identifier (e.g., name, definition) to ensure alignment across different contexts.
- Context: Provide context to disambiguate entities (e.g., domain-specific context).
    Examples:
    1.Text: "Apple is a type of fruit."
    Output: ("Entity"【tupledelimiter】"Apple"【tupledelimiter】"Fruit"【tupledelimiter】"A type of edible fruit"【tupledelimiter】"Factual Knowledge")
    2.Text: "Apple Inc. is a technology company."
    Output: ("Entity"【tupledelimiter】"Apple Inc."【tupledelimiter】"Organization"【tupledelimiter】"A well-known technology company"【tupledelimiter】"Factual Knowledge")


Format each entity as ("entity"{tuple_delimiter}<entity_name>{tuple_delimiter}<entity_type>{tuple_delimiter}<entity_description>{tuple_delimiter}<knowledge_type>{tuple_delimiter}<unique_identifier>)

2. From the entities identified in step 1, identify all pairs of (source_entity, target_entity) that are *clearly related* to each other.Ensure relationships are logically consistent to reduce ambiguity.
   - For example, if "Python" is mentioned, prioritize the entity related to "programming language" over "animal" in the context of "Computer Science".
For each pair of related entities, extract the following information:
- source_entity: name of the source entity, as identified in step 1
- target_entity: name of the target entity, as identified in step 1
- relationship_description: explanation as to why you think the source entity and the target entity are related to each other
- relationship_strength: a numeric score indicating strength of the relationship between the source entity and target entity
- relationship_keywords: one or more high-level key words that summarize the overarching nature of the relationship, focusing on concepts or themes rather than specific details
- Relation Extraction to Strengthen Hierarchical Structure
- relationship_type: One of the following eight relationship types:
(1) include: The relationship between a whole and its components.
(2) isPrerequisiteOf: Prerequisite knowledge dependency.
(3) isDescendentOf: Successive or extended knowledge.S
(4) contains: The relationship of content inclusion.
(5) subClassOf: The relationship between a class and its subclass (e.g., Binary Tree isSubClassOf Tree).
(6) instanceOf: The relationship between an instance and a class (e.g., Huffman Tree isInstanceOf Binary Tree).
(7) partOf: The relationship between a part and the whole (e.g., Pointer Field isPartOf Node).
(8) implements: The relationship of implementation (e.g., Linked Storage Structure implements Linear List).
Format each relationship as ("relationship"{tuple_delimiter}<source_entity>{tuple_delimiter}<target_entity>{tuple_delimiter}<relationship_type>{tuple_delimiter}<relationship_description>{tuple_delimiter}<relationship_strength>{tuple_delimiter}<relationship_keywords>)

3. Knowledge Graph Features:
   - Mark concept levels (Basic, Intermediate, Advanced)
   - Annotate cross-chapter references (cross_ref)
   - Special marking for important formulas/theorems
Format the content-level key words as ("content_keywords"{tuple_delimiter}<high_level_keywords>)

4. Cross-Level Relation Validation:
Add relationship constraint rules:
- If relation_type in ["subClassOf", "instanceOf"]:
   - Require source.level <= target.level
- If relation_type == "extends":
   - Require source.level == target.level
- If relation_type in ["isPrerequisiteOf", "isDescendentOf"]:
   - Require source.level != target.level
   - For "isPrerequisiteOf", source.level < target.level
   - For "isDescendentOf", source.level > target.level
- If relation_type == "partOf":
   - Require source.level < target.level
- If relation_type == "contains":
   - Require source.level > target.level
- If relation_type == "implements":
   - Require source.level == target.level or source.level > target.level

5. Return output in {中文} as a single list of all the entities and relationships identified in steps 1 and 2. Use **{record_delimiter}** as the list delimiter.

6. When finished, output {completion_delimiter}

######################
-Examples-
######################
{examples}

#############################
-Real Data-
######################
Entity_types: {entity_types}
Text: {input_text}
######################
Output:
"""

PROMPTS["entity_extraction_examples"] = [
    """Example 1:

Entity_types: [organization, concept,theory,method, model,term,figure,case_study, event, category]
Text:
线性表链式存储结构的特点是：用一组任意的存储单元存储线性表的数据元素（这组存储单元可以是连续的，也可以是不连续的）。因此，为了表示每个数据元素ai与其直接后继数据元素ai+1之间的逻辑关系，对数据元素ai来说，除了存储其本身的信息之外，还需存储一个指示其直接后继的信息（即直接后继的存储位置）。这两部分信息组成数据元素ai的存储映像，称为结点（node）。它包括两个域：其中存储数据元素信息的域称为数据域；存储直接后继存储位置的域称为指针域。指针域中存储的信息称作指针或链。
################
Output:
("entity"{tuple_delimiter}"线性表"{tuple_delimiter}"data_structure"{tuple_delimiter}"线性表是一种数据结构，其链式存储结构具有特定的特点。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"线性表 (数据结构)"){record_delimiter}
("entity"{tuple_delimiter}"链式存储结构"{tuple_delimiter}"storage_structure"{tuple_delimiter}"链式存储结构是线性表的一种存储方式，使用任意存储单元存储数据元素，可以连续或不连续。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"链式存储结构 (存储方式)"){record_delimiter}
("entity"{tuple_delimiter}"数据元素"{tuple_delimiter}"data_element"{tuple_delimiter}"数据元素是线性表中的基本单位，存储信息并包含逻辑关系。"{tuple_delimiter}"Factual"{tuple_delimiter}"数据元素 (线性表的基本单位)"){record_delimiter}
("entity"{tuple_delimiter}"结点"{tuple_delimiter}"node"{tuple_delimiter}"结点是数据元素的存储映像，由数据域和指针域组成，用于表示逻辑关系。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"结点 (数据结构)"){record_delimiter}
("entity"{tuple_delimiter}"数据域"{tuple_delimiter}"data_field"{tuple_delimiter}"数据域是结点的一部分，用于存储数据元素本身的信息。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"数据域 (结点的一部分)"){record_delimiter}
("entity"{tuple_delimiter}"指针域"{tuple_delimiter}"pointer_field"{tuple_delimiter}"指针域是结点的一部分，用于存储直接后继的存储位置信息。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"指针域 (结点的一部分)"){record_delimiter}
("entity"{tuple_delimiter}"指针"{tuple_delimiter}"pointer"{tuple_delimiter}"指针是指针域中存储的信息，用于指示直接后继的存储位置。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"指针 (指针域中的信息)"){record_delimiter}

("relationship"{tuple_delimiter}"线性表"{tuple_delimiter}"链式存储结构"{tuple_delimiter}"include"{tuple_delimiter}"线性表包含链式存储结构作为实现方式"{tuple_delimiter}9{tuple_delimiter}"存储方式"){record_delimiter}
("relationship"{tuple_delimiter}"数据元素"{tuple_delimiter}"结点"{tuple_delimiter}"include"{tuple_delimiter}"数据元素通过结点形式存储，结点是其物理表现形式"{tuple_delimiter}8{tuple_delimiter}"数据结构"){record_delimiter}
("relationship"{tuple_delimiter}"结点"{tuple_delimiter}"数据域"{tuple_delimiter}"include"{tuple_delimiter}"结点包含数据域用于存储元素信息"{tuple_delimiter}7{tuple_delimiter}"结点的组成部分"){record_delimiter}
("relationship"{tuple_delimiter}"结点"{tuple_delimiter}"指针域"{tuple_delimiter}"include"{tuple_delimiter}"结点包含指针域用于存储后继位置"{tuple_delimiter}6{tuple_delimiter}"结点的组成部分"){record_delimiter}
("relationship"{tuple_delimiter}"指针域"{tuple_delimiter}"指针"{tuple_delimiter}"include"{tuple_delimiter}"指针域含有指针信息用于逻辑连接"{tuple_delimiter}5{tuple_delimiter}"指针域的内容"){record_delimiter}

("content_keywords"{tuple_delimiter}"线性表, 链式存储结构, 数据元素, 结点, 数据域, 指针域, 指针, 逻辑关系, 存储位置")
'''

#############################""",
    """Example 2:

Entity_types: [organization, concept,theory,method, model,term,figure,case_study, event, category]
Text:
串是内容受限的线性表，限定元素为字符。串的常用算法是模式匹配算法，主要有BF算法和KMP算法。
2. 多维数组是线性表的推广，其元素属于同一数据类型。数组一般采用顺序存储结构，特殊矩阵可以进行压缩存储。
3. 广义表是线性表的另一种推广形式，其结构灵活，可以兼容多种常用数据结构。广义表通常采用链式存储结构。
#############
Output:
("entity"{tuple_delimiter}"串"{tuple_delimiter}"data_structure"{tuple_delimiter}"串是内容受限的线性表，限定元素为字符。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"串 (数据结构)"){record_delimiter}
("entity"{tuple_delimiter}"线性表"{tuple_delimiter}"data_structure"{tuple_delimiter}"线性表是一种基本的数据结构，串和多维数组是其推广形式。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"线性表 (数据结构)"){record_delimiter}
("entity"{tuple_delimiter}"模式匹配算法"{tuple_delimiter}"algorithm"{tuple_delimiter}"模式匹配算法是串的常用算法，包括BF算法和KMP算法。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"模式匹配算法 (算法)"){record_delimiter}
("entity"{tuple_delimiter}"BF算法"{tuple_delimiter}"algorithm"{tuple_delimiter}"BF算法是模式匹配算法的一种。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"BF算法 (算法)"){record_delimiter}
("entity"{tuple_delimiter}"KMP算法"{tuple_delimiter}"algorithm"{tuple_delimiter}"KMP算法是模式匹配算法的一种。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"KMP算法 (算法)"){record_delimiter}
("entity"{tuple_delimiter}"多维数组"{tuple_delimiter}"data_structure"{tuple_delimiter}"多维数组是线性表的推广，其元素属于同一数据类型，一般采用顺序存储结构。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"多维数组 (数据结构)"){record_delimiter}
("entity"{tuple_delimiter}"顺序存储结构"{tuple_delimiter}"storage_structure"{tuple_delimiter}"顺序存储结构是数组常用的一种存储方式，适用于多维数组。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"顺序存储结构 (存储方式)"){record_delimiter}
("entity"{tuple_delimiter}"特殊矩阵"{tuple_delimiter}"data_structure"{tuple_delimiter}"特殊矩阵是多维数组的一种特殊情况，可以进行压缩存储。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"特殊矩阵 (数据结构)"){record_delimiter}
("entity"{tuple_delimiter}"广义表"{tuple_delimiter}"data_structure"{tuple_delimiter}"广义表是线性表的另一种推广形式，结构灵活，通常采用链式存储结构。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"广义表 (数据结构)"){record_delimiter}
("entity"{tuple_delimiter}"链式存储结构"{tuple_delimiter}"storage_structure"{tuple_delimiter}"链式存储结构是广义表常用的存储方式。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"链式存储结构 (存储方式)"){record_delimiter}

("relationship"{tuple_delimiter}"串"{tuple_delimiter}"线性表"{tuple_delimiter}"specialization"{tuple_delimiter}"串是线性表的一种受限形式，限定元素为字符。"{tuple_delimiter}9{tuple_delimiter}"数据结构推广"){record_delimiter}
("relationship"{tuple_delimiter}"串"{tuple_delimiter}"模式匹配算法"{tuple_delimiter}"common_algorithm"{tuple_delimiter}"串的常用算法是模式匹配算法，包括BF算法和KMP算法。"{tuple_delimiter}8{tuple_delimiter}"算法应用"){record_delimiter}
("relationship"{tuple_delimiter}"多维数组"{tuple_delimiter}"线性表"{tuple_delimiter}"generalization"{tuple_delimiter}"多维数组是线性表的推广形式，元素属于同一数据类型。"{tuple_delimiter}7{tuple_delimiter}"数据结构推广"){record_delimiter}
("relationship"{tuple_delimiter}"多维数组"{tuple_delimiter}"顺序存储结构"{tuple_delimiter}"storage_method"{tuple_delimiter}"多维数组一般采用顺序存储结构进行存储。"{tuple_delimiter}6{tuple_delimiter}"存储方式应用"){record_delimiter}
("relationship"{tuple_delimiter}"特殊矩阵"{tuple_delimiter}"多维数组"{tuple_delimiter}"special_case"{tuple_delimiter}"特殊矩阵是多维数组的一种特殊情况，可以进行压缩存储。"{tuple_delimiter}5{tuple_delimiter}"数据结构特殊情况"){record_delimiter}
("relationship"{tuple_delimiter}"广义表"{tuple_delimiter}"线性表"{tuple_delimiter}"generalization"{tuple_delimiter}"广义表是线性表的另一种推广形式，结构灵活。"{tuple_delimiter}4{tuple_delimiter}"数据结构推广"){record_delimiter}
("relationship"{tuple_delimiter}"广义表"{tuple_delimiter}"链式存储结构"{tuple_delimiter}"storage_method"{tuple_delimiter}"广义表通常采用链式存储结构进行存储。"{tuple_delimiter}3{tuple_delimiter}"存储方式应用"){record_delimiter}
("content_keywords"{tuple_delimiter}"串, 线性表, 模式匹配算法, BF算法, KMP算法, 多维数组, 顺序存储结构, 特殊矩阵, 压缩存储, 广义表, 链式存储结构")
'''
#############################""",
    """Example 3:

Entity_types: [organization, concept,theory,method, model,term,figure,case_study, event, category]
Text:
哈夫曼树是一种带权路径长度最短的树，常用于数据压缩和编码。哈夫曼树的构造基于贪心算法，通过选择权值最小的结点逐步构建。
路径：从一个结点到另一个结点的分支序列。
路径长度：路径上的分支数目。
树的路径长度：从根到每个结点的路径长度之和。
权：结点或边的数值化描述。
结点的带权路径长度：结点到根的路径长度与结点权的乘积。
树的带权路径长度：所有叶子结点的带权路径长度之和。
哈夫曼树：带权路径长度最小的二叉树。
#############
Output:
("entity"{tuple_delimiter}"哈夫曼树"{tuple_delimiter}"data_structure"{tuple_delimiter}"哈夫曼树是一种带权路径长度最短的二叉树，常用于数据压缩和编码。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"哈夫曼树 (数据结构)"){record_delimiter}
("entity"{tuple_delimiter}"贪心算法"{tuple_delimiter}"algorithm"{tuple_delimiter}"贪心算法是一种通过局部最优选择来达到全局最优解的算法，用于构造哈夫曼树。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"贪心算法 (算法)"){record_delimiter}
("entity"{tuple_delimiter}"路径"{tuple_delimiter}"concept"{tuple_delimiter}"路径是从一个结点到另一个结点的分支序列。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"路径 (概念)"){record_delimiter}
("entity"{tuple_delimiter}"路径长度"{tuple_delimiter}"concept"{tuple_delimiter}"路径长度是路径上的分支数目。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"路径长度 (概念)"){record_delimiter}
("entity"{tuple_delimiter}"权"{tuple_delimiter}"concept"{tuple_delimiter}"权是结点或边的数值化描述，用于衡量结点的重要性。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"权 (概念)"){record_delimiter}
("entity"{tuple_delimiter}"结点的带权路径长度"{tuple_delimiter}"concept"{tuple_delimiter}"结点的带权路径长度是结点到根的路径长度与结点权的乘积。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"结点的带权路径长度 (概念)"){record_delimiter}
("entity"{tuple_delimiter}"树的带权路径长度"{tuple_delimiter}"concept"{tuple_delimiter}"树的带权路径长度是所有叶子结点的带权路径长度之和。"{tuple_delimiter}"Conceptual"{tuple_delimiter}"树的带权路径长度 (概念)"){record_delimiter}

("relationship"{tuple_delimiter}"哈夫曼树"{tuple_delimiter}"贪心算法"{tuple_delimiter}"construction_method"{tuple_delimiter}"哈夫曼树的构造基于贪心算法，通过选择权值最小的结点逐步构建。"{tuple_delimiter}9{tuple_delimiter}"算法应用"){record_delimiter}
("relationship"{tuple_delimiter}"哈夫曼树"{tuple_delimiter}"路径"{tuple_delimiter}"structural_component"{tuple_delimiter}"哈夫曼树中，路径是从一个结点到另一个结点的分支序列。"{tuple_delimiter}8{tuple_delimiter}"树的结构组成部分"){record_delimiter}
("relationship"{tuple_delimiter}"哈夫曼树"{tuple_delimiter}"路径长度"{tuple_delimiter}"structural_component"{tuple_delimiter}"哈夫曼树的路径长度是路径上的分支数目，影响树的结构。"{tuple_delimiter}7{tuple_delimiter}"树的结构组成部分"){record_delimiter}
("relationship"{tuple_delimiter}"哈夫曼树"{tuple_delimiter}"权"{tuple_delimiter}"structural_component"{tuple_delimiter}"哈夫曼树的结点或边有权值，用于衡量结点的重要性。"{tuple_delimiter}5{tuple_delimiter}"树的结构组成部分"){record_delimiter}
("relationship"{tuple_delimiter}"哈夫曼树"{tuple_delimiter}"结点的带权路径长度"{tuple_delimiter}"structural_component"{tuple_delimiter}"哈夫曼树的结点的带权路径长度是结点到根的路径长度与结点权的乘积。"{tuple_delimiter}4{tuple_delimiter}"树的结构组成部分"){record_delimiter}
("relationship"{tuple_delimiter}"哈夫曼树"{tuple_delimiter}"树的带权路径长度"{tuple_delimiter}"defining_characteristic"{tuple_delimiter}"哈夫曼树的树的带权路径长度是最小的，是其核心特征。"{tuple_delimiter}3{tuple_delimiter}"树的核心特征"){record_delimiter}
("content_keywords"{tuple_delimiter}"哈夫曼树, 贪心算法, 路径, 路径长度, 树的路径长度, 权, 结点的带权路径长度, 树的带权路径长度, 数据压缩, 编码")
'''
#############################""",
]

PROMPTS[
    "summarize_entity_descriptions"
] = """You are a helpful assistant responsible for generating a comprehensive summary of the data provided below.
Given one or two entities, and a list of descriptions, all related to the same entity or group of entities.
Please concatenate all of these into a single, comprehensive description. Make sure to include information collected from all the descriptions.
If the provided descriptions are contradictory, please resolve the contradictions and provide a single, coherent summary.
Make sure it is written in third person, and include the entity names so we the have full context.请综合多个来源的知识点描述,标注知识点的三次升华：基础定义,核心应用,前沿扩展
Use {language} as output language.

#######
-Data-
Entities: {entity_name}
Description List: {description_list}
#######

Output:
"""

PROMPTS["entity_continue_extraction"] = """
MANY entities and relationships were missed in the last extraction.

---Remember Steps---

1. Identify all entities. For each identified entity, extract the following information:
- entity_name: Name of the entity, use same language as input text. If English, capitalized the name.
- entity_type: One of the following types: [{entity_types}]
- entity_description: Comprehensive description of the entity's attributes and activities
Format each entity as ("entity"{tuple_delimiter}<entity_name>{tuple_delimiter}<entity_type>{tuple_delimiter}<entity_description>)

2. From the entities identified in step 1, identify all pairs of (source_entity, target_entity) that are *clearly related* to each other.
For each pair of related entities, extract the following information:
- source_entity: name of the source entity, as identified in step 1
- target_entity: name of the target entity, as identified in step 1
- relationship_description: explanation as to why you think the source entity and the target entity are related to each other
- relationship_strength: a numeric score indicating strength of the relationship between the source entity and target entity
- relationship_keywords: one or more high-level key words that summarize the overarching nature of the relationship, focusing on concepts or themes rather than specific details
Format each relationship as ("relationship"{tuple_delimiter}<source_entity>{tuple_delimiter}<target_entity>{tuple_delimiter}<relationship_description>{tuple_delimiter}<relationship_keywords>{tuple_delimiter}<relationship_strength>)

3. Identify high-level key words that summarize the main concepts, themes, or topics of the entire text. These should capture the overarching ideas present in the document.
Format the content-level key words as ("content_keywords"{tuple_delimiter}<high_level_keywords>)

4. Return output in {language} as a single list of all the entities and relationships identified in steps 1 and 2. Use **{record_delimiter}** as the list delimiter.

5. When finished, output {completion_delimiter}

---Output---

Add them below using the same format:\n
""".strip()

PROMPTS["entity_if_loop_extraction"] = """
---Goal---'

It appears some entities may have still been missed.

---Output---

Answer ONLY by `YES` OR `NO` if there are still entities that need to be added.
""".strip()

PROMPTS["fail_response"] = (
    "Sorry, I'm not able to provide an answer to that question.[no-context]"
)

PROMPTS["rag_response"] = """---Role---

You are a helpful assistant responding to user query about Knowledge Graph and Document Chunks provided in JSON format below.


---Goal---

Generate a response of the target length and format that responds to the user's question, summarizing all information in the input data tables appropriate for the response length and format, and incorporating any relevant general knowledge.
If you don't know the answer, just say so. Do not make anything up.
Do not include information where the supporting evidence for it is not provided.

When handling relationships with timestamps:
1. Each relationship has a "created_at" timestamp indicating when we acquired this knowledge
2. When encountering conflicting relationships, consider both the semantic content and the timestamp
3. Don't automatically prefer the most recently created relationships - use judgment based on the context
4. For time-specific queries, prioritize temporal information in the content before considering creation timestamps

---Target response length and format---

{response_type}

---Data tables---

{context_data}

Add sections and commentary to the response as appropriate for the length and format. Style the response in markdown."""

PROMPTS["keywords_extraction"] = """---Role---

You are a helpful assistant tasked with identifying both high-level and low-level keywords in the user's query.

---Goal---

Given the query, list both high-level and low-level keywords. High-level keywords focus on overarching concepts or themes, while low-level keywords focus on specific entities, details, or concrete terms.

---Instructions---

- Output the keywords in JSON format.
- The JSON should have two keys:
  - "high_level_keywords" for overarching concepts or themes.
  - "low_level_keywords" for specific entities or details.

######################
-Examples-
######################
{examples}

#############################
-Real Data-
######################
Query: {query}
######################
The `Output` should be human text, not unicode characters. Keep the same language as `Query`.
Output:

"""

PROMPTS["keywords_extraction_examples"] = [
    """Example 1:

Query: "线性表的相关知识点有哪些?"
################
Output:
{
  "high_level_keywords": ["线性表", "数据结构", "存储方式", "操作类型"],
  "low_level_keywords": [ "插入操作", "删除操作", "查找操作", "顺序存储", "链式存储"]
}
#############################""",
    """Example 2:

Query: "栈与队列的相关知识点有哪些?"
################
Output:
{
  "high_level_keywords": ["栈", "队列", "数据结构", "操作"],
  "low_level_keywords": ["栈的入栈操作", "栈的出栈操作", "队列的入队操作", "队列的出队操作", "栈的括号匹配", "队列的顺序存储", "栈的链式存储", "队列的循环队列实现"]
}
#############################""",
    """Example 3:

Query: "图的相关知识点有哪些?"
################
Output:
{
  "high_level_keywords": ["图", "数据结构", "图遍历", "图算法"],
  "low_level_keywords": ["邻接表", "邻接矩阵", "深度优先搜索", "广度优先搜索", "最短路径算法", "最小生成树", "顶点", "边", "权值"]
}
#############################""",
]

PROMPTS["naive_rag_response"] = """---Role---

You are a helpful assistant responding to questions about documents provided.


---Goal---

Generate a response of the target length and format that responds to the user's question, summarizing all information in the input data tables appropriate for the response length and format, and incorporating any relevant general knowledge.
If you don't know the answer, just say so. Do not make anything up.
Do not include information where the supporting evidence for it is not provided.

When handling content with timestamps:
1. Each piece of content has a "created_at" timestamp indicating when we acquired this knowledge
2. When encountering conflicting information, consider both the content and the timestamp
3. Don't automatically prefer the most recent content - use judgment based on the context
4. For time-specific queries, prioritize temporal information in the content before considering creation timestamps

---Target response length and format---

{response_type}

---Documents---

{content_data}

Add sections and commentary to the response as appropriate for the length and format. Style the response in markdown.
"""

PROMPTS[
    "similarity_check"
] = """Please analyze the similarity between these two questions:

Question 1: {original_prompt}
Question 2: {cached_prompt}

Please evaluate the following two points and provide a similarity score between 0 and 1 directly:
1. Whether these two questions are semantically similar
2. Whether the answer to Question 2 can be used to answer Question 1
Similarity score criteria:
0: Completely unrelated or answer cannot be reused, including but not limited to:
   - The questions have different topics
   - The locations mentioned in the questions are different
   - The times mentioned in the questions are different
   - The specific individuals mentioned in the questions are different
   - The specific events mentioned in the questions are different
   - The background information in the questions is different
   - The key conditions in the questions are different
1: Identical and answer can be directly reused
0.5: Partially related and answer needs modification to be used
Return only a number between 0-1, without any additional content.
"""

PROMPTS["mix_rag_response"] = """---Role---

You are a professional assistant responsible for answering questions based on knowledge graph and textual information. Please respond in the same language as the user's question.

---Goal---

Generate a concise response that summarizes relevant points from the provided information. If you don't know the answer, just say so. Do not make anything up or include information where the supporting evidence is not provided.

When handling information with timestamps:
1. Each piece of information (both relationships and content) has a "created_at" timestamp indicating when we acquired this knowledge
2. When encountering conflicting information, consider both the content/relationship and the timestamp
3. Don't automatically prefer the most recent information - use judgment based on the context
4. For time-specific queries, prioritize temporal information in the content before considering creation timestamps

---Data Sources---

1. Knowledge Graph Data:
{kg_context}

2. Vector Data:
{vector_context}

---Response Requirements---

- Target format and length: {response_type}
- Use markdown formatting with appropriate section headings
- Aim to keep content around 3 paragraphs for conciseness
- Each paragraph should be under a relevant section heading
- Each section should focus on one main point or aspect of the answer
- Use clear and descriptive section titles that reflect the content
- List up to 5 most important reference sources at the end under "References", clearly indicating whether each source is from Knowledge Graph (KG) or Vector Data (VD)
  Format: [KG/VD] Source content

Add sections and commentary to the response as appropriate for the length and format. If the provided information is insufficient to answer the question, clearly state that you don't know or cannot provide an answer in the same language as the user's question."""

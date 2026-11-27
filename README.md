# 陶瓷展签的工艺归属与公开证据

陶瓷展的合成工艺材料。实体名、人物及器物均为虚构。

## 资料

`materials/` 保存本地合成资料，每行是一个 UTF-8 JSON 对象。业务记录编号只在所在文件中唯一。各来源文书保持原有措辞，便于按原文定位。

工坊登记、展柜展签和访谈原本就是不同版式资料。材料段号只在单份记录内唯一。展签的篇幅按屏幕显示宽度计算。

### objects.jsonl

字段为 `id`、`title`、`alias`、`edition`、`parts`。id 区分单件、试样和系列。parts 为馆内使用的部位名。

### participants.jsonl

字段为 `id`、`label`、`aliases`、`role`。人员或作坊可用的已登记称呼，别名重合时仍要根据叙述确定所指。

### records.jsonl

字段为 `id`、`kind`、`date`、`author`、`passages`。原始材料按篇段存放。每个段落有局部段号、引用可见范围（public 或 internal）和未加工文字。

### curation.jsonl

字段为 `id`、`date`、`kind`、`object`、`evidence`、`text`。馆内已存在的确认或发稿记录，evidence 的每项为材料 id 和段号。

### label_stock.jsonl

字段为 `id`、`name`、`max_columns`、`priority`。展签选用的两类版面长度以及馆方要求优先呈现的归属属性。

## 资料核对

运行环境使用 Python 3.11.2 和标准库。进入项目目录运行以下命令，读取全部交接文件并核对字段、记录编号和资料引用。

```sh
python3 -m unittest discover -s tests -v
```

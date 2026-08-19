# Python 資料分析學習筆記（階段一～三）

> 學習路線：階段一 Python基礎 → 階段二 Pandas資料處理 → 階段三 視覺化與統計 → (階段四 JSL / 階段五 SPC-DOE，需要 JMP 環境)

---

## 階段一：Python 基礎

### 變數與型別轉換
```python
x = int(input("輸入："))      # str → int
y = float(input("輸入："))    # str → float
type(x)                        # 檢查型別
```
- `input()` 回傳一定是字串，運算前要轉型
- Python 是動態型別，變數不用宣告型別

### f-string 格式化輸出
```python
print(f"結果是 {x}")
print(f"BMI: {bmi:.2f}")      # :.2f 控制小數位數，只能用在 f-string 裡
```

### 條件判斷
```python
if x >= 90:
    print("優")
elif x >= 60:
    print("及格")
else:
    print("不及格")
```
- 比較運算子：`==` `!=` `>` `>=` `<` `<=`（`=`是賦值，`==`才是判斷相等）
- 邏輯運算子：`and` `or` `not`

### 迴圈
```python
for i in range(5):          # 跑固定次數 (0~4)
    print(i)

for item in my_list:        # 逐一取出 list 元素
    print(item)

i = 0
while i < 5:                # 依條件持續執行，要自己讓條件變化
    i += 1
```
- `for`：已知次數 / 逐一處理一批資料
- `while`：不確定要跑幾次，依條件決定

### list（串列）
```python
my_list = [1, 2, 3]
my_list[0]                   # 索引取值，從 0 開始算
my_list.append(4)            # 加到最後面
```

### 函式
```python
def my_func(a, b):
    return a + b             # return 回傳值(可存起來再利用)，跟 print 不同
```
- 參數沒有型別限制（動態型別/鴨子型別）：可傳數字、Series、list，只要函式內用到的運算該型別支援即可
- `if` 判斷式無法直接套用在整欄 Series 上（會報 `ValueError: truth value of a Series is ambiguous`），需搭配 `.apply()`

### 多重賦值（Tuple Unpacking）
```python
t_stat, p_value = stats.ttest_ind(a, b)      # 一次接住函式回傳的多個值
slope, intercept, r, p, err = stats.linregress(x, y)
```
- 逗號分隔的變數數量必須與右邊回傳值數量一致，否則報錯
- 不需要的值可用 `_` 忽略：`a, b, _ = func()`

---

## 階段二：Pandas 資料處理

### 建立 / 讀寫
```python
import pandas as pd

df = pd.DataFrame({"欄位A": [...], "欄位B": [...]})   # dict → DataFrame
df.to_csv("file.csv", index=False)                     # 存檔(index=False不存索引)
df2 = pd.read_csv("file.csv")                            # 讀檔
```
> 記憶體裡的 DataFrame 操作不會自動反映到硬碟檔案，要主動再呼叫 `to_csv()` 才會覆蓋寫回

### 觀察資料
```python
df.head()          # 前5筆
df.info()          # 型別/缺值概況
df.describe()      # 統計摘要
df.shape           # (列數,欄數)
```

### 新增欄位
```python
df["新欄"] = df["A"] / df["B"]                          # 向量化運算(優先用，效率高)
df["新欄"] = df["A"].apply(my_func)                      # 單欄套用含if判斷的函式
df["新欄"] = df.apply(lambda row: f(row["A"], row["B"]), axis=1)  # 需要同時用多欄才用，效率較低
```

### 篩選 / 排序
```python
df[df["欄位"] > 60]
df[(df["A"]>60) & (df["B"]==True)]              # 多條件用 & / |，且每個條件要括號包起來
df.sort_values("欄位", ascending=False)          # 由大到小；ascending是唯一參數，沒有descending
```

### 分組統計 groupby
```python
df.groupby("分類")["數值欄"].mean()
df.groupby("分類")["數值欄"].agg(["mean","count","max","min"])
```

### 缺失值處理
```python
import numpy as np
df.isna().sum()                                    # 各欄缺值數
df.dropna()                                        # 刪除有缺值的整列
df.dropna(subset=["欄位"])                          # 只看特定欄位
df["欄位"] = df["欄位"].fillna(df["欄位"].mean())    # 補平均值(優先於刪除)
df = df.fillna(df.mean(numeric_only=True))           # 一次補所有數值欄(跳過文字欄)
```

### 資料型別關係
```
list（Python內建）
  ↓
numpy.ndarray（支援向量化運算）
  ↓
pandas.Series（ndarray + index + name，DataFrame的一欄）
```
- `df["欄位"]` 型別是 `Series`，不是 list
- dict：`{"key": value}`，用 key 取值（`data["身高"]`），是「按欄」組織資料
- DataFrame 用 `.iloc[0]` 取某一「列」，dict 本身無法直接取列

---

## 階段三：資料視覺化與統計

### 環境設定
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei"]  # 中文字體(放最前面設定一次)
plt.rcParams["axes.unicode_minus"] = False
```

### 繪圖
```python
plt.plot(x, y)                # 折線圖 → 趨勢
plt.bar(x, y)                  # 長條圖 → 類別比較
plt.scatter(x, y)              # 散佈圖 → 兩變數關係
plt.hist(data, bins=20)        # 直方圖 → 分佈狀況
plt.axvline(值, color='red', linestyle='--', label='說明')  # 加垂直參考線
plt.title("標題"); plt.xlabel("X軸"); plt.ylabel("Y軸")
plt.legend()
plt.show()
```

### 產生模擬資料
```python
np.random.normal(平均值, 標準差, 筆數)   # 常態分佈(鐘型，多數集中在平均附近)
np.random.uniform(最小值, 最大值, 筆數)  # 均勻分佈(範圍內機率均等)
```

### 基礎統計量
```python
data.mean()  data.std()  data.max()  data.min()  np.median(data)
```
- 平均值≈中位數 → 接近常態分佈；差很多 → 可能有偏態或異常值

### t 檢定（比較兩組平均值是否有顯著差異）
```python
t_stat, p_value = stats.ttest_ind(group_A, group_B)
```
- **p值 < 0.05** → 兩組有顯著差異（不太可能只是隨機誤差）
- **p值 ≥ 0.05** → 沒有足夠證據說兩組不同
- t值 = 差異 ÷ 雜訊水準；p值才是判斷結論的依據
- 樣本數越大、標準差越小 → 越容易偵測出小差異

### 線性迴歸
```python
slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
```
- `slope`：斜率，x每+1，y平均變化多少（正負代表方向）
- `intercept`：截距
- `r_value**2`（R平方）：這條直線解釋了多少比例的y變化，越接近1擬合越好
- `p_value < 0.05`：這個線性關係統計上顯著

> **重要觀念**：R²低不代表「沒關係」，可能只是「不是線性關係」（例如倒U型曲線）。永遠先畫散佈圖看形狀，再套統計公式。

---

## 常用除錯 / 檢查工具
```python
type(變數)              # 確認型別 (str/int/list/dict/Series/ndarray/DataFrame)
%whos                    # (Jupyter限定) 列出所有已定義變數/函式
函式名??                 # (Jupyter限定) 看函式原始碼
函式名?                  # (Jupyter限定) 看函式docstring說明
import os; os.getcwd()   # 看目前工作資料夾路徑
```

---

## DOE 概念補充（無JMP環境，先建立觀念）

- **因子(Factor)**：要測試的變數；**水準(Level)**：因子測試的數值
- **全因子設計**：測試所有組合，2因子2水準 → 2ⁿ次實驗
- **部分因子設計**：用「定義關係」(如 E = A×B×C×D) 犧牲高階交互作用資訊，換取實驗次數減半甚至更多
- **解析度(Resolution)**：越高代表犧牲的交互作用階數越高、代價越小（Resolution V 通常是不錯的選擇）
- **正交性(Orthogonality)**：設計良好的實驗中，看某因子±組的平均差異，其他因子的影響會互相抵消，可放心歸因給該因子
- Python可用 `itertools.product()` 手動建構因子組合；有網路環境可用 `pyDOE2` 套件自動產生設計表

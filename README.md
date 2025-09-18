# Python Machine Learning Project

這是一個包含多種機器學習算法實現和資料分析的專案，主要使用 Python 進行開發。

## 📋 專案概述

本專案包含以下主要功能：
- **K-最近鄰居 (KNN) 分類器**：用於客戶流失預測
- **遺傳演算法 (Genetic Algorithm)**：解決任務分配優化問題
- **線性回歸分析**：分析出生與死亡人數的關係
- **資料探索性分析 (EDA)**：使用 Iris 資料集進行視覺化分析
- **模型評估工具**：計算預測準確率

## 🗂️ 檔案結構

```
python-ML/
├── knn.py                 # KNN 分類器實現
├── ga.py                  # 遺傳演算法實現
├── test.py                # 線性回歸範例
├── eval.py                # 模型評估工具
├── start.py               # 專案啟動檔案
├── test2.py               # Pandas 基礎操作範例
├── EDAtest                # 探索性資料分析
├── test.ipynb             # Jupyter Notebook 範例
├── data/
│   ├── train.csv          # 訓練資料
│   ├── test.csv           # 測試資料
│   ├── train_gt.csv       # 訓練標籤
│   ├── val.csv            # 驗證資料
│   ├── val_gt.csv         # 驗證標籤
│   ├── val_pred.csv       # 驗證預測結果
│   ├── test_pred.csv      # 測試預測結果
│   └── born_and_death.xlsx # 出生死亡統計資料
└── labelme-env/           # 虛擬環境
```

## 🛠️ 環境設置

### 必要套件
```bash
pip install pandas numpy matplotlib scikit-learn seaborn openpyxl
```

### 虛擬環境
專案包含 `labelme-env` 虛擬環境，可直接使用：
```bash
# 啟動虛擬環境 (Windows)
labelme-env\Scripts\activate

# 啟動虛擬環境 (Linux/Mac)
source labelme-env/bin/activate
```

## 🚀 使用方法

### 1. KNN 客戶流失預測
```bash
python knn.py
```
- 自動載入訓練資料並訓練模型
- 對測試資料進行預測
- 輸出預測結果至 `test_pred.csv`

**特色功能：**
- 資料預處理和特徵工程
- 數值特徵標準化
- 可調整 K 值參數

### 2. 遺傳演算法任務分配
```bash
python ga.py
```
- 解決學生任務分配優化問題
- 使用多種遺傳演算法策略
- 輸出最佳分配方案和總時間成本

**演算法參數：**
- 族群大小：50
- 世代數：1500
- 突變率：0.1
- 交配率：0.7
- 錦標賽選擇大小：3

### 3. 線性回歸分析
```bash
python test.py
```
- 分析台北市出生與死亡人數關係
- 視覺化回歸結果
- 計算模型評估指標

### 4. 模型評估
```bash
python eval.py ground_truth_file predicted_file [--no-details]
```

**範例：**
```bash
# 評估驗證集預測結果
python eval.py val_gt.csv val_pred.csv

# 僅顯示準確率
python eval.py val_gt.csv val_pred.csv --no-details
```

### 5. 資料探索分析
```bash
python EDAtest
```
- 使用 Iris 資料集進行視覺化分析
- 生成特徵分佈直方圖

## 📊 資料集說明

### 客戶流失資料集
包含客戶的各種特徵：
- **人口統計**：性別、年齡、伴侶狀況等
- **服務資訊**：網路服務、合約類型、付款方式等
- **財務資訊**：月費、總費用等
- **目標變數**：客戶是否流失 (Yes/No)

### 出生死亡統計資料
台北市歷年出生與死亡人數統計，用於回歸分析。

## 🧮 演算法實現細節

### KNN 分類器
- **距離計算**：歐幾里得距離
- **決策規則**：多數決投票
- **預處理**：
  - 類別變數編碼
  - 數值特徵標準化
  - 特殊值處理

### 遺傳演算法
- **編碼方式**：整數編碼（學生編號）
- **選擇策略**：錦標賽選擇
- **交配方式**：單點交配
- **突變策略**：隨機基因突變
- **菁英策略**：保留最佳個體

## 📈 結果範例

### KNN 分類器準確率
在驗證集上的表現可通過以下指令查看：
```bash
python eval.py val_gt.csv val_pred.csv
```

### 遺傳演算法求解結果
演算法會輸出 10 個不同問題的最佳解至 `results.txt`。

## 🔧 自定義配置

### 調整 KNN 參數
在 `knn.py` 中修改：
```python
knn = KNearestNeighbors(k=29)  # 調整 K 值
```

### 調整遺傳演算法參數
在 `ga.py` 中修改：
```python
ga = GeneticAlgorithm(
    pop_size=50,           # 族群大小
    generations=1500,      # 世代數
    mutation_rate=0.1,     # 突變率
    crossover_rate=0.7,    # 交配率
    tournament_size=3,     # 錦標賽大小
    elitism=True,          # 是否使用菁英策略
    random_seed=42         # 隨機種子
)
```

## 📝 注意事項

1. 確保所有 CSV 檔案都在正確路徑
2. 執行前請檢查必要套件是否已安裝
3. 大型資料集可能需要較長處理時間
4. 建議在虛擬環境中運行以避免套件衝突

## 🤝 貢獻指南

歡迎提交 Issue 和 Pull Request 來改善此專案！

## 📄 授權

此專案採用 MIT 授權條款。


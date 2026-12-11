# NumPy Study Notes (Roman Urdu)

Ye notes tumhare bheje hue NumPy topics ko revise karne ke liye hain.

## 1. NumPy kya hai?
NumPy Python ki library hai jo numerical data aur arrays ke saath fast calculations karne ke kaam aati hai.

```python
import numpy as np
arr = np.array([10, 20, 30])
```

## 2. Array information
- `arr.ndim`: dimensions ki tadaad.
- `arr.shape`: har dimension ka size.
- `arr.size`: total elements.
- `arr.dtype`: elements ka data type.
- `arr.itemsize`: ek element ka size bytes mein.

## 3. Arithmetic and broadcasting
`+`, `-`, `*`, `/`, `**` arrays par element-wise kaam karte hain. Broadcasting compatible shapes par chhoti array ya scalar ko bari array ke saath operate karne deta hai.

## 4. Indexing and slicing
- `arr[0]`: pehla element.
- `arr[-1]`: aakhri element.
- `arr[1:4]`: index 1 se 3 tak.
- `arr[::-1]`: reverse.
- 2D array mein `arr[row, column]` use hota hai.

## 5. Filtering
`arr[arr > 50]` values return karta hai. `np.where(arr > 50)` matching indexes return karta hai.

## 6. Aggregation
- `np.sum()`, `np.mean()`, `np.max()`, `np.min()`
- `np.median()`, `np.std()`, `np.var()`
- `axis=0` columns par operation karta hai.
- `axis=1` rows par operation karta hai.

## 7. Sorting and unique values
- `np.sort(arr)`: sorted copy deta hai.
- `np.unique(arr)`: unique values deta hai.
- `np.unique(arr, return_counts=True)`: unique values aur unki frequency deta hai.
- `np.searchsorted()` sorted array mein insertion position batata hai.

## 8. Copy, view, flatten, and ravel
- `copy()` independent copy banata hai.
- `view()` original data share karta hai.
- `flatten()` 1D copy banata hai.
- `ravel()` mumkin ho to view return karta hai.

## 9. Reshape, resize, join, and split
- `reshape()` shape change karta hai; total elements same rehne chahiye.
- `np.resize()` output size badalne par values repeat ya truncate kar sakta hai.
- `concatenate()` existing axis par arrays join karta hai.
- `stack()` new axis add karta hai.
- `array_split()` uneven parts bhi bana sakta hai.

## 10. Random functions
- `np.random.rand()` random decimal values [0, 1) deta hai.
- `np.random.ranf()` random floating values deta hai.
- `np.random.randn()` standard normal distribution se values deta hai.
- `np.random.randint(low, high, size)` integers deta hai; high include nahi hota.
- `np.random.shuffle()` array ko in-place shuffle karta hai.

## 11. Matrix operations
- `A * B`: element-wise multiplication.
- `A @ B` ya `np.dot(A, B)`: matrix/vector product.
- `A.T`: transpose.
- `np.linalg.det(A)`: determinant.
- `np.linalg.inv(A)`: inverse; square aur invertible matrix zaroori hai.

## 12. Important cautions
- `np.argmax()` 2D array par axis na dene se flattened index deta hai.
- `np.where(condition)` indexes deta hai; `arr[condition]` values deta hai.
- `np.searchsorted()` ke liye array sorted honi chahiye.
- `np.resize()` aur `reshape()` ek jaisi cheezen nahi.
- Correlation association batati hai; causation prove nahi karti.
- Weighted score ke weights ka total aam tor par 1 hona chahiye.

## Practice questions
1. 20 students ke marks ka array banao aur average, maximum, minimum nikalo.
2. 70 se kam marks walay students filter karo.
3. 2D array mein har row ka average nikalo.
4. `copy()` aur `view()` ka difference khud test karo.
5. 3 subjects ke liye weights `[0.2, 0.3, 0.5]` use karke weighted score nikalo.
6. Student scores ko descending order mein rank karo.

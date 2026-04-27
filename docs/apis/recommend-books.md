# recommend-books

获取推荐书籍。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/recommend_books`

## 测试

```powershell
python tests/weread_api_test.py recommend-books
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

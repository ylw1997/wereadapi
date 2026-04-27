# book-search

获取图书搜索页数据。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/book/search`

## 测试

```powershell
python tests/weread_api_test.py book-search
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

# underlines

获取章节划线。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/book/underlines`

请求参数/请求体：

```json
query: bookId/chapterUid
```

## 测试

```powershell
python tests/weread_api_test.py underlines --book-id 3300008485 --chapter-uid 1
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

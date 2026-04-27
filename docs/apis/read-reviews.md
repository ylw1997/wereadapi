# read-reviews

获取章节热门想法。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/book/readReviews`

请求参数/请求体：

```json
{"bookId":"","chapterUid":1,"reviews":[...]}
```

## 测试

```powershell
python tests/weread_api_test.py read-reviews --book-id 3300008485 --chapter-uid 1 --range "0-10"
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

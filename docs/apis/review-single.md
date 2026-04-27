# review-single

获取书评详情。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/review/single`

请求参数/请求体：

```json
query: reviewId
```

## 测试

```powershell
python tests/weread_api_test.py review-single --review-id <reviewId>
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

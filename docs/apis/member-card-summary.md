# member-card-summary

获取会员卡信息。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/pay/memberCardSummary`

请求参数/请求体：

```json
query: pf
```

## 测试

```powershell
python tests/weread_api_test.py member-card-summary
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

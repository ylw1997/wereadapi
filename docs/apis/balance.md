# balance

获取账户余额。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/pay/balance`

请求参数/请求体：

```json
{"pf":"ios"}
```

## 测试

```powershell
python tests/weread_api_test.py balance
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

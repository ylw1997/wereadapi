# weblogin

使用扫码信息进行 Web 登录。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/login/weblogin`

请求参数/请求体：

```json
{"info":"login-getinfo 返回的数据"}
```

## 测试

```powershell
python tests/weread_api_test.py weblogin --info-json '{...}'
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

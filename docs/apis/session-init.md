# session-init

初始化登录会话。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/login/session/init`

请求参数/请求体：

```json
{"vid":"","skey":"","rt":""}
```

## 测试

```powershell
python tests/weread_api_test.py session-init --info-json '{...}'
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

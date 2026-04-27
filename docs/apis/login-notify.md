# login-notify

通知后台前端已登录。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/login/notify`

## 测试

```powershell
python tests/weread_api_test.py login-notify
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

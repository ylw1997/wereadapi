# category-info

获取分类详情。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/categoryinfo`

请求参数/请求体：

```json
query: rank/categoryId
```

## 测试

```powershell
python tests/weread_api_test.py category-info --category-id all
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

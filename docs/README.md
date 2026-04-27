# 微信读书 API 文档

## 通用约定

- Base URL: `https://weread.qq.com`
- Cookie 从环境变量 `WEREAD_COOKIE` 读取
- 大部分用户接口需要 Cookie
- 阅读进度和章节内容接口需要签名参数
- 章节内容返回的是加密片段，测试脚本会解密后返回 `html/style/format`

## 当前接口

- [login-getuid 获取扫码登录 uid](apis/login-getuid.md)
- [confirm-url 生成扫码确认链接](apis/confirm-url.md)
- [login-getinfo 查询扫码登录信息](apis/login-getinfo.md)
- [weblogin Web 登录](apis/weblogin.md)
- [session-init 初始化会话](apis/session-init.md)
- [renewal Cookie 续期](apis/renewal.md)
- [login-notify 登录通知](apis/login-notify.md)
- [shelf-sync 同步书架](apis/shelf-sync.md)
- [shelf-sync-book 获取迷你书架数据](apis/shelf-sync-book.md)
- [shelf-book-ids 查询书籍是否在书架](apis/shelf-book-ids.md)
- [shelf-add 添加到书架](apis/shelf-add.md)
- [book-info 图书详情](apis/book-info.md)
- [book-publicinfos 批量公开图书信息](apis/book-publicinfos.md)
- [book-search 图书搜索页数据](apis/book-search.md)
- [chapter-infos 章节目录](apis/chapter-infos.md)
- [get-progress 阅读进度](apis/get-progress.md)
- [read-init 开始阅读](apis/read-init.md)
- [read 上报阅读进度](apis/read.md)
- [bookmark-list 书签列表](apis/bookmark-list.md)
- [chapter-content 章节内容解密](apis/chapter-content.md)
- [underlines 章节划线](apis/underlines.md)
- [read-reviews 章节热门想法](apis/read-reviews.md)
- [user 用户信息](apis/user.md)
- [categories 分类列表](apis/categories.md)
- [category-info 分类详情](apis/category-info.md)
- [category-books 分类图书](apis/category-books.md)
- [recommend-books 推荐书籍](apis/recommend-books.md)
- [balance 账户余额](apis/balance.md)
- [member-card-summary 会员卡信息](apis/member-card-summary.md)
- [review-list 书评列表](apis/review-list.md)
- [review-single 书评详情](apis/review-single.md)
- [review-add 新增书评](apis/review-add.md)

## 常用请求头

```http
User-Agent: Mozilla/5.0 ...
cookie: <WEREAD_COOKIE>
Content-Type: application/json
```

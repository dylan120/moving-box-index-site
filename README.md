# Moving Box Index Site

Moving Box Index 的零依赖静态产品、隐私和支持页面。本仓库只承载公开网站，不包含 iOS 源码、用户数据、签名文件或商店凭据。

## 本地校验

```bash
python3 scripts/validate_site.py
python3 -m http.server 8080
```

本地访问 `http://localhost:8080/`、`/privacy/` 和 `/support/`。正式发布后还必须匿名验证 GitHub Pages 的三个 HTTPS 地址，再把最终 URL 写入 App Store Connect。

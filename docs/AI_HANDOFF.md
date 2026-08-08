# Moving Box Index Site AI 工作交接

> 更新时间：2026-08-09
> 正式项目：工作区 `sites/moving-box-index-site`
> 当前分支：`feature/bootstrap-site`

## 本轮目标与结果

- 为 Moving Box Index 的 App Store Connect 发布准备独立静态官网。
- 已建立响应式 `/`、`/privacy/`、`/support/` 页面，使用公开联系邮箱 `dylan120liu@gmail.com` 和网站版权标识 `© 2026 Dylan Liu`。
- 首页只描述当前已实现的离线箱级记录、照片、搜索、二维码/短码、标签、搬家日状态与 CSV 导出，不把尚未落地的 iCloud 备份、RoomPlan、Spotlight 或连续扫码写成现有能力。
- 商业事实采用用户确认值：免费试用，Lifetime Unlock 为 StoreKit 非消耗型一次性购买，美国价格 US$14.99；其他地区以 App Store 本地价格为准。
- 隐私页说明设备端存储、系统照片选择器、只在用户启动时使用相机扫码、用户主动导出、Apple StoreKit 购买处理，以及当前照片孤儿文件的已知清理边界。

## 本地验证

```bash
python3 scripts/validate_site.py
python3 -m http.server 8080
```

校验脚本覆盖三个必需页面、公开联系/版权/IAP 事实、相对链接、占位文本和未发布能力误述。静态 HTML 不依赖 JavaScript，移动端断点、键盘焦点和 Reduce Motion 已提供基础样式。

## 发布与未覆盖风险

- 尚未创建或核验 GitHub 远端 `https://github.com/dylan120/moving-box-index-site`，未推送 PR、未合并、未配置 GitHub Pages，也未完成匿名 HTTPS、移动端/桌面端公开验收。
- 公开仓库可见性属于需确认的外部发布决策；未经确认不得创建、公开或推送仓库。
- 预计 Pages 地址为 `https://dylan120.github.io/moving-box-index-site/`，Privacy 与 Support 最终 URL 必须等 Pages 成功后按真实基址核验，当前不得填入 App Store Connect。
- App 的 IAP 实现仍由 iOS 项目任务负责；若最终免费限制、解锁范围、Product ID 或购买路径变化，必须同步网站页面并重跑校验。
- 发布前需扫描待推送文件与 Git 历史，确认无密钥、证书、profile、`.env`、测试账号、个人数据、内部绝对路径、缓存、source map 或未授权素材。

## 下一步

1. 确认仓库可见性并核验当前 GitHub 身份对 `dylan120` 的权限及精确远端是否存在。
2. 按 GitHub Flow 从 `feature/bootstrap-site` 发起 PR，合并后配置最小权限 GitHub Pages。
3. 匿名验证首页、Privacy、Support 的 HTTPS 200、导航、移动端/桌面端、联系信息和版权后，把证据写入 App 与 Site 交接。

# GitHub 上传说明

推荐仓库名：`engineering-data-portfolio`

## 方法一：网页拖拽（第一次上传最简单）

1. 登录 GitHub，右上角 `+` → `New repository`。
2. Repository name 填 `engineering-data-portfolio`。
3. Description 可填：`Mechanical design and industrial data analysis portfolio`。
4. 选择 `Public`；不要勾选添加 README、`.gitignore` 或 License，因为文件夹中已经有。
5. 点击 `Create repository`。
6. 在新仓库页面点击 `uploading an existing file`，或 `Add file` → `Upload files`。
7. 解压下载的 ZIP 到一个单独文件夹，打开解压后的文件夹。
8. **选中该文件夹里面的全部文件和子文件夹**，拖进浏览器上传区域。不要只上传 ZIP，也不要多套一层 `github_portfolio/`。
9. 等待文件列表加载完成；Commit message 填 `Initial portfolio release`。
10. 选择提交到 `main` 分支，点击 `Commit changes`。

上传完成后，仓库首页应直接看到本项目的 `README.md`，并显示四个项目和图表。

## 方法二：GitHub Desktop（以后更新更省事）

1. 安装并登录 GitHub Desktop。
2. 解压 ZIP。
3. GitHub Desktop 选择 `File` → `Add local repository`；如果提示尚不是 Git 仓库，选择创建仓库。
4. Local path 选择解压后的 `github_portfolio` 文件夹。
5. 填写提交说明，例如 `Improve project documentation`，点击 `Commit to main`。
6. 点击 `Publish repository`，仓库名填写 `engineering-data-portfolio`。
7. 取消 `Keep this code private` 才会公开，确认后发布。

以后修改文件后，只需在 GitHub Desktop：

1. 查看左侧变更；
2. 填写 Summary；
3. 点击 `Commit to main`；
4. 点击 `Push origin`。

## 上传后必须做的检查

- 首页是否直接显示 README，而不是只看到一个 ZIP；
- 四个项目目录、Notebook、数据、图表和机械脚本是否都存在；
- README 中的四张图是否正常显示；
- 仓库 Settings → General → Social preview 可补一张项目图，但不是必需；
- 复制仓库链接，填入简历中的“作品集链接”；
- 公开仓库不要上传手机号、身份证、住址、密码、API Key、Cookie 或企业内部数据。

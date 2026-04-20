# form_demo

一个基于 Django 5 的表单练习项目，包含普通表单、ModelForm、注册表单和学生信息录入表单。


## 安装依赖

如果本地还没有安装 Django，可以先执行：

```bash
pip install django
```

如果你使用虚拟环境，建议先激活环境再安装依赖。

## 启动项目

在项目根目录（包含 `manage.py` 的目录）执行：

```bash
python manage.py migrate
python manage.py runserver
```

启动成功后，默认访问地址是：

```text
http://127.0.0.1:8000/
```

## 访问入口

项目的主路由配置在 `form_demo/urls.py`，所有功能页面都挂载在 `/front/` 下。

### 页面路由

| 页面 | 地址 | 说明 |
| --- | --- | --- |
| 首页 / 留言板 | `/front/` | 展示留言表单 |
| 注册页 | `/front/register` | 展示注册表单 |
| 文章页 | `/front/article` | 展示文章表单 |
| 学生信息录入页 | `/front/student-form/` | 展示学生信息录入表单 |

## 跳转逻辑

### 1. 首页 `/front/`

- `GET` 请求：
  - 进入 `front.views.index`
  - 创建 `MessageBoardForm`
  - 渲染 `templates/index.html`
- `POST` 请求：
  - 接收表单数据
  - 调用 `form.is_valid()` 做校验
  - 校验通过后直接返回提交内容
  - 校验失败后返回“表单验证失败！”

### 2. 注册页 `/front/register`

- `GET` 请求：渲染 `templates/register.html`
- `POST` 请求：
  - 进入 `front.views.register_view`
  - 使用 `RegisterForm` 校验手机号和两次密码
  - 手机号格式错误、手机号已存在、两次密码不一致都会校验失败
  - 校验通过后返回手机号

### 3. 文章页 `/front/article`

- `GET` 请求：渲染 `templates/article.html`
- `POST` 请求：
  - 进入 `front.views.article_view`
  - 使用 `ArticleForm` 做校验
  - 校验通过后返回标题和内容

### 4. 学生信息录入页 `/front/student-form/`

- `GET` 请求：
  - 创建空的 `StudentForm`
  - 渲染 `templates/student_form.html`
- `POST` 请求：
  - 提交后进行表单校验
  - 校验通过后渲染 `templates/success.html`
  - 成功页会展示学号、姓名、年龄、邮箱、专业
  - 成功页提供“返回继续录入”链接，跳回学生表单页

## 表单校验规则

### `MessageBoardForm`

- 标题：最少 2 个字符，最多 20 个字符
- 内容：文本域
- 邮箱：必须是合法邮箱格式

### `RegisterForm`

- 手机号：必须匹配中国手机号格式
- 密码：两次输入必须一致
- 示例中手机号 `18888888888` 会被视为已存在并报错

### `ArticleForm`

- 基于模型 `front.models.Article`
- 使用 `ModelForm` 自动生成字段
- `title` 和 `content` 有长度校验
- `category` 为必填项

### `StudentForm`

- 学号：10 位，且必须以 `202` 开头
- 姓名：2 到 10 个字符
- 年龄：15 到 30 之间
- 邮箱：合法邮箱格式
- 专业：必填

## 项目结构

```text
form_demo/
├── manage.py
├── db.sqlite3
├── form_demo/
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── front/
│   ├── forms.py
│   ├── forms_new.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
└── templates/
    ├── index.html
    ├── register.html
    ├── article.html
    ├── student_form.html
    └── success.html
```

## 说明

- 项目使用 SQLite，无需额外配置数据库。
- 当前项目主要用于练习 Django 表单验证、ModelForm 和页面跳转流程。
- 如果要访问管理后台，可以先执行：

```bash
python manage.py createsuperuser
```

然后访问：

```text
http://127.0.0.1:8000/admin/
```
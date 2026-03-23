# NetworkClipboard

## 介绍

`NetworkClipboard` 是使用 `flask` 和 `JavaScript` 编写的、运行在局域网内的剪切板。
可以在局域网内共享一段代码和文件。

## 编译与运行

### 依赖项

* npm
* python3
* pip
* flask

### 编译

需要运行

```sh
python3 -m venv venv
source venv/bin/activate
pip install flask
bash build.sh
```

### 运行

```sh
python3 main.py
```

### 清理编译后的文件

```sh
bash clean.sh
```


# Observing Bash Internals · 系列选题规划 (TODO)

> 从可复现的实验现象出发，通过 `/proc`、`strace`、`ps` 等工具观察 Bash 与 Linux 内核之间的真实交互。

## 已发布

- [x] **EP001** · Bash 进程替换之为什么 `cat` 持有同一管道的两个文件描述符？ (`ep001.html`)
  - 关键词：进程替换 `<(...)`、`/dev/fd/63`、文件描述符继承、打开文件描述（open file description）、匿名管道
- [x] **EP002** · Here-Document (`<<EOF`) 与 Here-String (`<<<`)：Bash 如何把文本喂给标准输入？ (`ep002.html`)
  - 关键词：`pipe2`、`/tmp/sh-thd.*` 临时文件与立即 `unlink`、匿名管道阈值（Bash 5.1+）、`dup2` 到 fd 0
- [x] **EP003** · 重定向的求值顺序：为什么 `>out 2>&1` 和 `2>&1 >out` 结果截然不同？ (`ep003.html`)
  - 关键词：从左到右解析、`dup2(fd, 1)` 与 `dup2(1, 2)`、文件描述符表指针复制
- [x] **EP004** · 管道与子 Shell：为什么 `echo hello | read var` 之后 `$var` 还是空的？ (`ep004.html`)
  - 关键词：`fork`、管道两端进程模型、`lastpipe` 选项、`shopt -s lastpipe`
- [x] **EP005** · `exec` 的双重身份：替换当前进程映像 vs 修改当前 Shell 的文件描述符 (`ep005.html`)
  - 关键词：`execve`、无命令参数时的 `exec 3>file`、持久重定向与关闭描述符 `exec 3>&-`
- [x] **EP006** · 后台任务 `&`、`nohup` 与 `SIGHUP`：终端关闭时后台进程为什么会死（或活着）？ (`ep006.html`)
  - 关键词：进程组（PGID）、会话（SID）、控制终端、交互式 Shell 的 `huponexit`
- [x] **EP007** · `Ctrl+C` 到底发给了谁？前台进程组与 `SIGINT` 的传递路径 (`ep007.html`)
  - 关键词：TTY 行规程、`tcsetpgrp`、前台进程组、`wait` 与信号处理
- [x] **EP008** · 命令替换 `$(...)` 如何捕获输出？尾随换行符为什么总是被吞掉？ (`ep008.html`)
  - 关键词：匿名管道读取、`pipe2`、`SIGCHLD`、POSIX 规范对尾随 `\n` 的裁剪、管道继承与死锁

## 选题池 (Backlog)
- [ ] **EP009** · `set -e` (`errexit`) 的陷阱：为什么有些失败的命令没有让脚本退出？
  - 关键词：复合命令上下文、`if` / `&&` / `||` 条件抑制、函数与子 Shell 继承
- [ ] **EP010** · 通配符 `*` 展开与 `ARG_MAX`：为什么 `rm *` 会报 `Argument list too long`？
  - 关键词：路径名展开时机、`execve` 内核限制、`getconf ARG_MAX`、`xargs` 分批

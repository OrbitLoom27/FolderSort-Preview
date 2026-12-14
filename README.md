# FolderSort · File organizer

Sort known file types into folders by category or modified month.

![FolderSort worked example](example.png)

**[Download for Windows x64](https://github.com/OrbitLoom27/FolderSort-Preview/releases/latest/download/FolderSort-v1.0.0-windows-x64.zip)** · [中文使用说明](#中文使用说明) · [Custom work on Ko-fi](https://ko-fi.com/quietloopscripts/commissions) · [All five tools](#more-tools)

## Quick start

1. Extract the ZIP and open `FolderSort.exe`. This is an unsigned Windows build. You can also run the Python source below.
2. Select a folder containing your sample files. Only top-level files are processed. Dot-prefixed files, symbolic links and Office lock files are skipped.
3. Choose your options and select **Preview**. Check the proposed results.
4. Select **Apply changes** and confirm.

**Apply changes real filenames or paths.** Start with a copy of a small folder on a local NTFS drive. Avoid synchronized or shared folders. Existing destinations are never overwritten. Moving requires a filesystem that supports hard links. If a move fails, the app tries to roll back the completed moves. Keep a backup and check any error report.

## How it works

Sorts common images, documents, tables, audio, video and archives. Month mode uses local modification time (YYYY-MM). Unrecognized extensions, subfolders and shortcuts are left alone. A failed run may leave empty target directories.

The app works locally. It has no upload step, account requirement or analytics.

## Python and command line

Use Python 3.12 with Tk for the desktop interface. On Linux you may need your distribution's `python3-tk` package. Run these commands from the repository folder in an activated virtual environment.

```sh
python -m pip install -r requirements.txt
python app.py
```

For the command line, replace `./sample` with your folder. The first command is a preview. The second performs the operation.

```sh
python app.py "./sample" --group type
python app.py "./sample" --group type --apply
python app.py --help
python -m unittest -v
```

## Custom work

[Request a custom Python script](https://ko-fi.com/quietloopscripts/commissions?commissionAlias=99340f4564) · [Ask for a Python bug-fix quote](https://ko-fi.com/quietloopscripts/commissions?commissionAlias=ab3c295acc)

Send a short example of the input and expected output on Ko-fi before ordering. Use made-up data and remove any secrets. Please keep private files out of public GitHub issues.

## 中文使用说明

[下载 Windows 64 位版](https://github.com/OrbitLoom27/FolderSort-Preview/releases/latest/download/FolderSort-v1.0.0-windows-x64.zip)，解压后双击 `FolderSort.exe`。界面为英文。点击 Browse 选择文件夹，再点 Preview 预览，核对后点击 Apply changes 并确认。只处理当前目录，不递归。程序在本地运行，无需登录。

将常见图片、文档、表格、音频、视频和压缩包分类。month 模式按本地修改月份整理。未知格式、子目录和快捷方式保持原样。若执行失败，可能留下空的分类目录。

执行会改变原文件名或位置。先在本地 NTFS 测试目录用副本试用，保持备份。不要直接操作同步或共享目录。重名会停止。需支持硬链接，失败时尝试回滚，请核对错误提示。

[需要其他功能？在 Ko-fi 联系我](https://ko-fi.com/quietloopscripts/commissions)

## More tools

[BatchRename](https://github.com/OrbitLoom27/BatchRename-Preview) · [SheetMerge](https://github.com/OrbitLoom27/SheetMerge-Excel-CSV) · [PDF BatchKit](https://github.com/OrbitLoom27/PDF-BatchKit) · [ImageShrink](https://github.com/OrbitLoom27/ImageShrink-Batch)

## Release verification

Windows v1.0.0 ZIP SHA-256

`1903cdb4d71c9d4b08725fc39390a97ba4f7d1a6135a265822cf73e44efc9dda`

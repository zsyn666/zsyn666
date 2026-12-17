import json, os, urllib.request
from pathlib import Path

user = "zsyn666"
url = f"https://github.com/{user}/"
projects = [
 ("Kaku-Chinese","Kaku Chinese","Rust · macOS","维护 Kaku 中文分支，默认启用简体中文，自动发布 Intel、Apple Silicon 和通用安装包。","A fork of Kaku with Simplified Chinese enabled by default and automated Intel, Apple Silicon and universal builds."),
 ("Intelligent-Resource-Circulation-Platform","校园资源智能流转平台","Next.js · FastAPI · PostgreSQL","用语义搜索把失物招领、闲置物品和借用需求联系起来。获「创新之星」，已归档。","Semantic search for lost items, sharing and borrowing on campus. Awarded Innovation Star. Archived."),
 ("sshpass-win","sshpass-win","Rust · Windows","为 Windows 原生 SSH 工具提供 sshpass 兼容支持，无需 MSYS 或 Cygwin。","Native sshpass compatibility for Windows without MSYS or Cygwin."),
 ("KST-WF3000A_immortalwrt_25.12","ImmortalWrt · WF3000A","Linux · Shell · GitHub Actions","为 KST WF3000A 补充设备支持，从源码自动构建精简固件。","Device support and automated builds of minimal firmware for the KST WF3000A."),
 ("SafetyHelmet","SafetyHelmet","Python · YOLOv8 · Streamlit","用目标检测识别工地人员是否佩戴安全帽，在网页中展示检测结果。","A web interface for checking hard-hat use on construction sites with object detection."),
 ("ponwrt-ung00a","PonWrt · UNG00A","GPON · Airoha AN7581 · GitHub Actions","基于 PonWrt 为 Unionman UNG00A 光猫构建固件，改进 IPv6 PPPoE 硬件流卸载。","PonWrt firmware for the Unionman UNG00A GPON terminal with improved IPv6 PPPoE hardware offloading."),
 ("JiYuTrainer_Next","JiYuTrainer_Next","C · C++ · Windows","维护 JiYuTrainer 的 Windows 分支，重新设计主窗口和状态指示，修复组件被占用时的启动问题。","A Windows fork of JiYuTrainer with a redesigned main window, color-coded status indicators and a startup fix for components already in use.")
]
def fetch(page):
    req = urllib.request.Request(f"https://api.github.com/users/{user}/repos?type=owner&per_page=100&page={page}",headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"]})
    with urllib.request.urlopen(req,timeout=30) as response:
        return json.load(response)
repos = {}
page = 1
while True:
    batch = fetch(page)
    repos.update({r["name"]:r for r in batch if not r["private"] and r["name"]!=user})
    if len(batch)<100: break
    page += 1
assert all(p[0] in repos for p in projects)
for en in [False,True]:
    def t(zh,eng): return eng if en else zh
    md = """![zsyn666 · Developer tools / Firmware / AI](assets/banner.svg)

""" + t('**简体中文** · [English](README.en.md)','[简体中文](README.md) · **English**') + '\n\n'
    md += t('我喜欢从自己遇到的小麻烦开始做项目。给旧款 Mac 打包中文终端，给路由器编译精简固件，也用 AI 帮同学找回丢失的东西。','I build tools for problems I run into, from packaging a Chinese-language terminal for Intel Macs to building lightweight router firmware and helping students find lost items with AI.')+'\n\n'
    md += '> 🏆 **'+t('创新之星** · 第二十七届全国学生数字素养提升实践活动 · 创新开发赛道','Innovation Star** · 27th National Student Digital Literacy Practice Activity · Innovative Development')+'  \n> ['+t('校园资源智能流转平台','Campus Resource Sharing Platform')+']('+url+projects[1][0]+')\n\n'
    md += '## '+t('常用技术','Tools I use')+'\n\n![C, C++, Rust, Python, TypeScript, Next.js, FastAPI, PostgreSQL, Linux, Bash, GitHub Actions](assets/stack.svg)\n\n'
    md += '## '+t('精选项目','Selected projects')+'\n\n<table>\n'
    for i,(name,title,stack,zh,eng) in enumerate(projects):
        if en and i==1: title='Campus Resource Sharing'
        if i%2==0: md+='<tr>\n'
        last_single = i%2==0 and i==len(projects)-1
        size = 'colspan="2"' if last_single else 'width="50%"'
        md+=f'<td {size} valign="top">\n<a href="{url}{name}"><b>{title}</b></a> · ⭐ {repos[name]["stargazers_count"]}<br>\n<sub>{stack}</sub>\n<p>{t(zh,eng)}</p>\n</td>\n'
        if i%2 or last_single: md+='</tr>\n'
    md+='</table>\n\n'+t('更多固件','More firmware')+f' · [360 T7]({url}360T7_immortalwrt_25.12) · [x86-64]({url}X86_immortalwrt_25.12) · [RAX3000H]({url}RAX3000H_immortalwrt_25.12)\n\n'
    md+='## '+t('开源足迹','Open source activity')+'\n\n'
    md+=t('公开项目（不含主页） | 非 Fork | 收到的 Stars | 仓库被 Fork 次数','Public repos excluding profile | Non-forks | Stars received | Forks received')+'\n:---:|:---:|:---:|:---:\n'
    md+=' | '.join(str(n) for n in [len(repos),sum(not r['fork'] for r in repos.values()),sum(r['stargazers_count'] for r in repos.values()),sum(r['forks_count'] for r in repos.values())])+'\n\n'
    md+='''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg">
  <img alt="GitHub contribution snake" src="assets/snake.svg" width="100%">
</picture>

'''
    md+='['+t('浏览所有仓库','Browse repositories')+'](https://github.com/zsyn666?tab=repositories) · [Skill Icons](https://github.com/tandpfun/skill-icons) · [Snk](https://github.com/Platane/snk)\n'
    assert md.count('<td ')==len(projects) and md.count('</tr>')==(len(projects)+1)//2
    Path(t('README.md','README.en.md')).write_text(md,encoding='utf8')

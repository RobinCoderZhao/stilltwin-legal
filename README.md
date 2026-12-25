# StowCam · 私摄

Public support, privacy and terms for StowCam on iPhone and iPad. These pages contain no app source, user media or advertising software. For help, contact [414108176@qq.com](mailto:414108176@qq.com?subject=StowCam). Please do not post private media or passwords in issues.

## App Store links

| Language | Support URL | Privacy policy URL | Terms of use | Privacy choices |
| --- | --- | --- | --- | --- |
| English | [Support](https://robincoderzhao.github.io/stilltwin-legal/) | [Privacy](https://robincoderzhao.github.io/stilltwin-legal/privacy/) | [Terms](https://robincoderzhao.github.io/stilltwin-legal/privacy/terms.html) | [Choices](https://robincoderzhao.github.io/stilltwin-legal/privacy/#choices) |
| 简体中文 | [Support](https://robincoderzhao.github.io/stilltwin-legal/zh/) | [Privacy](https://robincoderzhao.github.io/stilltwin-legal/zh/privacy/) | [Terms](https://robincoderzhao.github.io/stilltwin-legal/zh/privacy/terms.html) | [Choices](https://robincoderzhao.github.io/stilltwin-legal/zh/privacy/#choices) |
| 日本語 | [Support](https://robincoderzhao.github.io/stilltwin-legal/ja/) | [Privacy](https://robincoderzhao.github.io/stilltwin-legal/ja/privacy/) | [Terms](https://robincoderzhao.github.io/stilltwin-legal/ja/privacy/terms.html) | [Choices](https://robincoderzhao.github.io/stilltwin-legal/ja/privacy/#choices) |
| Español | [Support](https://robincoderzhao.github.io/stilltwin-legal/es/) | [Privacy](https://robincoderzhao.github.io/stilltwin-legal/es/privacy/) | [Terms](https://robincoderzhao.github.io/stilltwin-legal/es/privacy/terms.html) | [Choices](https://robincoderzhao.github.io/stilltwin-legal/es/privacy/#choices) |
| 한국어 | [Support](https://robincoderzhao.github.io/stilltwin-legal/ko/) | [Privacy](https://robincoderzhao.github.io/stilltwin-legal/ko/privacy/) | [Terms](https://robincoderzhao.github.io/stilltwin-legal/ko/privacy/terms.html) | [Choices](https://robincoderzhao.github.io/stilltwin-legal/ko/privacy/#choices) |
| Français | [Support](https://robincoderzhao.github.io/stilltwin-legal/fr/) | [Privacy](https://robincoderzhao.github.io/stilltwin-legal/fr/privacy/) | [Terms](https://robincoderzhao.github.io/stilltwin-legal/fr/privacy/terms.html) | [Choices](https://robincoderzhao.github.io/stilltwin-legal/fr/privacy/#choices) |
| Deutsch | [Support](https://robincoderzhao.github.io/stilltwin-legal/de/) | [Privacy](https://robincoderzhao.github.io/stilltwin-legal/de/privacy/) | [Terms](https://robincoderzhao.github.io/stilltwin-legal/de/privacy/terms.html) | [Choices](https://robincoderzhao.github.io/stilltwin-legal/de/privacy/#choices) |

The terms explain the product and point to the [Apple Standard EULA](https://www.apple.com/legal/internet-services/itunes/dev/stdeula/). They do not replace the App Store license.

## Maintenance

Edit the language files in `content/`. The first row of each document contains its heading and introduction. The remaining rows are section titles and text. Keep sections in the same order across languages, including the privacy choices section. When the wording changes, update each localized date and the machine-readable date in `scripts/build.py`.

```sh
python3 scripts/build.py
python3 scripts/check.py
```

Commit the generated HTML along with its sources. GitHub Pages serves the root of `main`. After deployment, run `python3 scripts/check.py --online` to verify all public documents against the local files.

All pages are independent static HTML with local CSS and icon assets. No JavaScript, external fonts, analytics scripts or tracking cookies are added by this site. [GitHub Pages hosting information](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection).

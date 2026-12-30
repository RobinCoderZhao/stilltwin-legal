# StowCam · 私摄

[中文官网](https://robincoderzhao.github.io/stilltwin-legal/zh/) · [双份保存演示](https://robincoderzhao.github.io/stilltwin-legal/zh/#demo) · [English](https://robincoderzhao.github.io/stilltwin-legal/)

Product, support, privacy and terms for StowCam on iPhone and iPad. These pages contain no app source, user media or advertising software. For help, contact [414108176@qq.com](mailto:414108176@qq.com?subject=StowCam). Please do not post private media or passwords in issues.

Each existing support URL is also a product page. Append `#demo` for the copy and deletion example, `#privacy` for the on-device privacy tour, `#pro` for the free limit and one-time purchase, or `#support` for contact and FAQs. The demo switches between static examples. It has no file picker or access to Photos.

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

## Release and maintenance

The prelaunch page says the app is coming soon. After confirming the public App Store listing for Apple ID `6851936258`, set `STORE_URL` in `scripts/home.py` to the verified URL, rebuild and check all languages. This switches the primary action to the store and keeps the demo available. Only promote features available in the public version.

Edit homepage copy in `content/home/`, the template in `scripts/home.py` and layout in `assets/home.css`. English is the root and the default search language. All seven pages have localized social cards. [XML sitemap](https://robincoderzhao.github.io/stilltwin-legal/sitemap.xml) and [text sitemap](https://robincoderzhao.github.io/stilltwin-legal/sitemap.txt) cover the 21 canonical URLs.

For legal text and FAQs edit the language files directly under `content/`. The first row of each document contains its heading and introduction. The remaining rows are section titles and text. Keep sections in the same order across languages, including the privacy choices section. When legal wording changes, update each localized date and the machine-readable date in `scripts/build.py`.

```sh
python3 scripts/build.py
python3 scripts/check.py
```

Commit the generated HTML along with its sources. GitHub Pages serves the root of `main`. After deployment, run `python3 scripts/check.py --online` to verify all public documents against the local files.

All pages are independent static HTML with local CSS and icon assets. No JavaScript, external fonts, analytics scripts or tracking cookies are added by this site. [GitHub Pages hosting information](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection).


## Screenshots and WebKit checks

The phone screens and coastal scene are the localized App Store marketing assets from build 2. The sample images were generated with AI for the app. No personal gallery, user photos or production data are used. For new source art, run `python3 scripts/prepare-images.py /path/to/1.0.0-2` with the archive folder containing `Raw/Phone` and `Artwork` and with `cwebp` installed. The encoded images are committed. Ordinary HTML builds only require Python 3.

Run the following on macOS using zsh and Xcode. This offline check loads the local pages in an isolated WebKit view, decodes the assets and exercises the example states, screenshot controls, languages and FAQ. The test script runs only in the local tool.

```sh
mkdir -p .preview
swiftc -parse-as-library scripts/WebPreview.swift -o .preview/check
.preview/check {en,zh,fr,de,ja,ko,es}-{320-700,375-812,390-844,430-932,768-1024,820-1180,1024-768,1280-860,1440-900}-audit
.preview/check zh-390-844 zh-1440-920 zh-390-844-demo en-1280-900-tour
```

Rebuild the share cards when the headline, brand, screenshots or hero layout changes. The `share` mode renders the same page using `scripts/share.css`.

```sh
.preview/check {en,zh,fr,de,ja,ko,es}-1200-630-share
for lang in en zh fr de ja ko es
do
  sips -z 630 1200 -s format jpeg -s formatOptions 90 ".preview/$lang-1200-630-share.jpg" --out "assets/images/share-$lang.jpg"
done
python3 scripts/check.py
```

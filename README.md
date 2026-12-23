# Cartoonify Your Image

**Turn any photo into a cartoon-style picture with one command.** A small Python script using OpenCV, with no AI model and nothing to train.

![The same portrait before and after: the right one has dark cartoon outlines](docs/screenshots/before-after.jpg)

Left: the sample photo, which is AI-made. Right: what the script made from it.

## Run it

You need Python 3.

```bash
git clone https://github.com/bhavishyasingla1/Cartoonify_Your_Image.git
cd Cartoonify_Your_Image
pip install -r requirements.txt
python cartoonify.py sample.jpg --output cartoon.png
```

Use your own photo in place of `sample.jpg`. Add `--show` to open the result in a window.

## How it works

1. Make the photo grey and blur it a little to remove noise.
2. Find the edges with adaptive thresholding. These become the outlines.
3. Smooth the colours with a bilateral filter, which keeps the edges sharp.
4. Put the outlines on top of the smooth colours.
5. Sharpen the final picture.

## Files

| File | What it is |
|---|---|
| `cartoonify.py` | The script |
| `sample.jpg` | A photo to try |
| `Demo Video.mp4` | A short demo |
| `Cartoonify Image Project Report.docx` | The project report |

**Tip:** photos with good light and a plain background give the cleanest outlines.

---

Made by [Bhavishya Singla](https://bhavishyasingla.com). I build things with AI and show you how. [GitHub](https://github.com/bhavishyasingla1) · [LinkedIn](https://www.linkedin.com/in/bhavishyasingla1/)

# Adversarial Attacks: Turning a Cat into a Dog

Fooling **ResNet50**, an image classifier pretrained on ImageNet, into calling my cat a **golden retriever**, by changing every pixel by at most 4 out of 255.

## Result

![Cat to dog](images/cat_to_dog.png)

The two photos look the same to us. The model sees a cat in the first one and a dog in the second one.

### Gradio chat demo

I built a small chat app to show the attack. First I send the original photo, then the attacked one.

| 1. Original photo | 2. Attacked photo |
|:---:|:---:|
| ![Original](images/chat_original.png) | ![Attacked](images/chat_attacked.png) |
| **Egyptian cat** (35.0%) | **golden retriever** (99.9%) |

The model is **more confident about the fake answer** (99.9%) than it was about the real photo (35.0%).

### All results

| Attack | Change per pixel | Model's top answer |
|---|---|---|
| None (original photo) | 0 | Egyptian cat, 34.4% |
| FGSM, untargeted | at most 2/255 | Siamese cat, 26.5% |
| PGD, targeted (golden retriever) | at most 4/255 | **golden retriever, 100.0%** |

FGSM made the model wrong, but it only moved to another cat breed. Targeted PGD pushed it all the way to a dog.

## The idea

To a model, an image is just numbers. My cat photo (after resizing) is 150,528 of them: 224 × 224 pixels × 3 colors.

An adversarial attack changes those numbers by tiny, carefully chosen amounts. A human still sees the same photo, but the model gives a different answer. **The model itself is not changed.** Only the input image is.

To decide which way to move each pixel, the attack uses the model's **gradient**. In training, the gradient tells you how to change the weights to make the model less wrong. Here it's turned around: it tells you how to change each pixel to push the model toward the answer you want.

## How it works

1. Load `resnet50` with its default ImageNet weights. ImageNet normalization is placed inside a small wrapper, so the attack works on normal pixel values from 0 to 1.
2. Preprocess the photo: resize to 256 → center crop 224 → convert to tensor.
3. **FGSM (untargeted):** one step. Move every pixel by ε in the direction that makes the model more wrong.

   ```
   x_adv = x + ε · sign(∇x Loss(true class))
   ```

4. **PGD (targeted):** 40 small steps toward the target class. After each step, the noise is pulled back so no pixel moves more than ε from the original.

   ```
   repeat 40 times:
       x_adv = x_adv − α · sign(∇x Loss(target class))
       x_adv = clip(x_adv, x − ε, x + ε)
       x_adv = clip(x_adv, 0, 1)
   ```

   with `ε = 4/255`, `α = 1/255` and target = golden retriever.
5. **Gradio demo:** a chat app that sends the original and attacked photos to the model and shows its replies.

## Files

| File | What it does |
|---|---|
| `01_fgsm_pgd.ipynb` | Loads ResNet50, runs FGSM and targeted PGD, shows the results and launches the Gradio demo |
| `clean_image.py` | Fixes the photo's rotation and removes hidden metadata (EXIF) before publishing |
| `cat_clean.jpg` | The cleaned cat photo |
| `images/` | Screenshots for this README |

## Run it

From the repo root (see the [main README](../README.md) for setup), open `01_fgsm_pgd.ipynb`, select the `venv` kernel and run all cells. The last cell starts the Gradio demo at `http://127.0.0.1:7860`.

The first run downloads the ResNet50 weights (about 100 MB).

## What I learned

- An adversarial attack changes the input, not the model. The same gradient used for training can be used to fool a trained model.
- Untargeted attacks only make the model wrong (here, a different cat). Targeted attacks make it say exactly what you choose.
- PGD with many small steps is much stronger than one FGSM step.
- I fixed several bugs from the book's demo code: the noise limit was added instead of replaced (so ε wasn't enforced), the sign of the gradient was never used, and the target label was never defined.
- Phone photos can contain hidden data like location and rotation, so I clean images before putting them in a public repo.

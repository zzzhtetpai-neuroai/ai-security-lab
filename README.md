# AI Security Lab

My hands-on AI security projects: attacking and defending machine learning models and AI systems, built while learning each topic step by step.

Each folder in this repo is a separate project with its own README that explains the idea, how the code works, how to run it and what I learned. Browse the folders above to see them.

## Running a project

All projects share one virtual environment at the root of the repo. Open the project folder and run its notebook:

```bash
git clone https://github.com/zzzhtetpai-neuroai/ai-security-lab.git
cd ai-security-lab
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

A GPU (CUDA) is used automatically if available. Every project also runs on a CPU.

## Learning resources

These projects were built while studying the following book. I wrote my own versions of the attacks, ran them, fixed bugs I found in the book's code and reorganized everything.

- *Practical AI Security: A Hands-on Guide to Attacking, Defending, and Securing Modern AI Systems* by Harriet Farlow (No Starch Press)

## Author

Htet Pai, IT Business student at iU (Tokyo)
GitHub: [@zzzhtetpai-neuroai](https://github.com/zzzhtetpai-neuroai)

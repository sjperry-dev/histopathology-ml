# Classifying cells in colon tissue images

I used Python, scikit-learn and PyTorch to compare two ways of classifying tissue samples. On the binary task my support vector machine (SVM) scored higher than the convolutional neural network (CNN). On the four-class task the SVM got 75% right, but it missed four out of five cells labelled ‘others’.

[Read the experiment report](report.md) · [Check the calculations](errors.py) · [See the tests](test_errors.py)

![Recall by cell type, from 91% for epithelial cells to 20% for others](recall.svg)

The figure that stood out to me was how often the model called those cells fibroblasts. It did that 172 times. It only got 74 of them right.

| Task | Model | Test images | Macro F1 |
| --- | --- | ---: | ---: |
| Four cell types | RBF SVM | 2,359 | 0.6276 |
| Binary cancer label | RBF SVM with colour features | 3,580 | 0.9046 |
| Binary cancer label | CNN | 3,580 | 0.8822 |

## Check the four-class results

Run these commands from the repository with Python 3.10 or later. No packages or image downloads are needed.

```sh
python errors.py
python -m unittest -v
```

You should get `Accuracy 0.7512  Macro F1 0.6276` and a fresh copy of the chart. The script works from the [original test counts](figures/cell-matrix.png). The tests check recall because swapping the rows and columns would leave F1 unchanged.

I used AI assistance to prepare this analysis of my RMIT results. The models haven't been retrained here. The report covers the patient splits, model selection and limitations of the original comparison.

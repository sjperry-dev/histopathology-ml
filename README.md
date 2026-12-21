# Where did the other cells go?

My four-class SVM got about three quarters of the test images right. Of the 377 cells labelled ‘others’, it got 74 right. It called 172 of them fibroblasts.

![Recall ranges from 91% for epithelial cells to 20% for others](recall.svg)

That also helps explain why the fibroblast results look so different depending on which number you read. The model picked up 178 of 235 fibroblasts, but only 178 of its 409 fibroblast predictions were correct.

## Checking the numbers

Run `python errors.py` with Python 3.10+ to calculate precision, recall, F1 and accuracy and redraw the chart. Run `python -m unittest -v` to check the result against the original output. No packages or image downloads are needed.

[The counts](errors.py) come from the saved confusion matrix in my RMIT experiment. The calculation and chart are a new, AI-assisted analysis. An absent class scores zero. Transposing the matrix would swap precision and recall and leave macro F1 unchanged, so the tests check individual recalls too.

| Task | Test crops | Model | Macro F1 |
| --- | ---: | --- | ---: |
| Cell type | 2,359 | RBF SVM | 0.6276 |
| Binary cancer label | 3,580 | RBF SVM | 0.9046 |
| Binary cancer label | 3,580 | CNN | 0.8822 |

## Why two test sets?

Some images had a binary label only. I split patients separately for each task, then selected all the crops for those patients. Splitting individual images could put tissue from the same person on both sides of the split.

For the binary task I combined 100 principal components with colour and contrast features and chose the decision threshold on validation scores. The SVM finished ahead of my augmented CNN on this split. That doesn't establish a general advantage for SVMs.

These are historical results. Only the four-class metrics are recalculated here. I inspected test results during development, so a fresh comparison needs untouched patients. The course image files and patient mapping aren't included. Aggregate counts can't tell us whether a handful of patients accounted for most errors. This is an image classification experiment with no clinical validation.

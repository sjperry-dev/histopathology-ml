# Classifying cells in colon tissue images

My SVM got 75% of the cell types right. The figure that stood out to me was the 20% recall for ‘others’.

Of the 377 cells in that group, it called 172 fibroblasts and got 74 right.

![Recall by cell type, from 91% for epithelial cells to 20% for others](recall.svg)

You can see the same problem from the other end. The model picked up 178 of the 235 fibroblasts, which sounds fairly good until you see that it labelled 409 cells as fibroblasts.

## What I tried

I split the data by patient. Some patients had a lot more images than others and I didn't want cells from the same person in both training and testing. The binary task had extra images without a cell type, so I did the splits separately.

For the binary task I compared the colour and contrast in the centre of each crop with the whole image. I added those features to 100 principal components and chose the SVM threshold on the validation set. That model finished ahead of the CNN I trained with flips and small rotations.

| Task | Model | Test images | Macro F1 |
| --- | --- | ---: | ---: |
| Four cell types | RBF SVM | 2,359 | 0.6276 |
| Binary cancer label | RBF SVM | 3,580 | 0.9046 |
| Binary cancer label | CNN | 3,580 | 0.8822 |

These are saved results from my RMIT work. I looked at test results during development, so I'd want a fresh set of patients for another comparison. The labels apply to image crops. I didn't evaluate patient diagnoses.

## Recalculating the four-class results

With Python 3.10 or later, run

```sh
python errors.py
python -m unittest -v
```

[errors.py](errors.py) uses the counts from my original confusion matrix to recalculate the scores and draw the chart. The tests check recall as well as F1 because swapping the rows and columns would leave F1 unchanged.

I used AI assistance for this follow-up analysis. The training images and patient records aren't included, and these commands don't retrain the models.

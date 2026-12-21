# What the overall score missed

Sam Perry · Computational machine learning · [Project and runnable analysis](README.md)

I started with two questions about 27 × 27 pixel crops of colon tissue. Could I tell which of four cell types I was looking at? Could I predict the binary cancer label supplied with the crop? The two questions used different sets of images. Comparing their F1 scores directly wouldn't tell me which model was better.

## Keeping patients together

Some patients contributed far more images than others. A random split of the images could have put cells from the same person on both sides of the split. I split the patients first, then looked up the images belonging to each group.

| Task | Patients | Training crops | Validation | Test |
| --- | ---: | ---: | ---: | ---: |
| Cell type | 60 | 5,847 | 1,690 | 2,359 |
| Binary label | 98 | 12,339 | 4,361 | 3,580 |

For cell type I grouped patients by their most common cell label before splitting. For the binary task I ranked patients by their proportion of positive images and divided them into five groups. I stratified on those groups so the splits would include patients with different proportions of positive images. The extra 10,384 crops only had a binary label.

## The cell I kept getting wrong

![The four-class test confusion matrix from my notebook, with actual classes in rows and predictions in columns](figures/cell-matrix.png)

Read across the bottom row. Of the 377 cells labelled ‘others’, 172 ended up in fibroblast, 97 in inflammatory and 34 in epithelial. That leaves 74 correct.

Now read down the fibroblast column. The model found 178 of the 235 actual fibroblasts, which gives 75.7% recall. But it predicted fibroblast 409 times, so precision was only 43.5%. Almost as many of those predictions came from the ‘others’ group as from actual fibroblasts.

I got 1,772 of 2,359 crops right. The epithelial cells alone accounted for 1,021 correct predictions. Macro F1 gives the four classes equal weight, which is why I kept it alongside accuracy.

The saved test result of **0.6276 macro F1** came from the class-balanced RBF SVM with C = 1 and the default scale setting for gamma. The notebook displays that result before a later three-fold search grouped by patient. That search selected gamma = 0.01 and scored 0.5800 on average across folds. I wouldn't attribute the earlier test result to that later search.

## Did the extra features help?

These are the binary results on the same validation split. The gap between training and validation was largest for the random forest.

| Model | Training macro F1 | Validation macro F1 |
| --- | ---: | ---: |
| Logistic regression | 0.8450 | 0.8450 |
| Random forest | 0.9660 | 0.8663 |
| RBF SVM on pixels | 0.9130 | 0.8961 |
| RBF SVM with PCA, colour features and tuned threshold | 0.9218 | 0.9005 |

I tried 40, 50, 100 and 150 principal components. The best of those runs used 100 and scored 0.8958, almost exactly what I got from the pixels alone.

The cell sits in the middle of the crop, so I measured each colour channel twice, once across the whole crop and once in the middle 13 × 13 pixels. I used the mean, standard deviation, minimum and maximum, then added a ten-bin histogram for each channel across the whole crop. That made 54 features alongside the 100 principal components.

I fitted the PCA and feature scaling on the training split. I then tried the distinct SVM decision scores from the validation set as cut-offs. A threshold of about −0.292 gave the highest validation macro F1. This is a decision score, not a probability.

The gain over the pixel SVM was about 0.0044. Several things changed together, including class weighting. To isolate the effect of colour, I'd hold the weights and threshold selection procedure fixed and repeat the comparison with and without those 54 features.

## Why I kept an earlier CNN checkpoint

![Validation macro F1 over ten epochs. The highest point is at index six.](figures/cnn-validation.png)

I trained two convolutional layers with 32 and 64 filters, max pooling and a classifier with dropout. I used horizontal and vertical flips and small rotations on training images. The run used Adam with a learning rate of 0.001 and a class-weighted loss.

The graph starts at zero, so the peak at six is the seventh epoch. From epoch seven to ten, training loss fell from 0.3673 to 0.3556 while validation macro F1 fell from 0.8730 to 0.8439. I restored the weights from the best validation epoch before testing.

On the 3,580 binary test crops the SVM scored **0.9046** and the CNN **0.8822**. The CNN actually had slightly higher recall for the positive label, 0.89 against 0.88. Its precision was lower, 0.80 against 0.85.

## How far I’d take this result

These scores describe image crops. A patient who contributed more images had more influence on the result. The next thing I'd check is the spread of errors across patients, which I can't reconstruct from the aggregate counts. I also inspected test results during development. A fresh model comparison would need untouched patients. This work didn't test clinical diagnosis.

## Sources and reproducibility

This report adapts my RMIT experiment and saved notebook outputs. Both figures come directly from the notebook. The course materials included prepared data and lab examples. My original work used some lab code and ChatGPT for concept clarification, proofreading, presentation design and references. The portfolio analysis and editing were also AI-assisted.

The repository includes the aggregate four-class matrix and an [independent calculation](errors.py) of its metrics. The other results are historical. No patient-level files, course notebooks or trained weights are included. A comparable public dataset alone wouldn't reproduce the original labels and patient assignments.

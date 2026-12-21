"""Recalculate the four-class results from the saved test confusion matrix."""
from html import escape

LABELS = ('epithelial', 'fibroblast', 'inflammatory', 'others')
# Actual classes down the side, predictions across the top.
COUNTS = ((1021, 35, 38, 25), (9, 178, 19, 29),
          (45, 24, 499, 60), (34, 172, 97, 74))


def evaluate(matrix):
    """Return accuracy and (precision, recall, F1) per class, including absent ones."""
    if not matrix or any(len(row) != len(matrix) for row in matrix):
        raise ValueError('Expected a square matrix')
    if any(type(x) is not int or x < 0 for row in matrix for x in row):
        raise ValueError('Counts must be non-negative integers')
    total = sum(map(sum, matrix))
    if total == 0:
        raise ValueError('No samples')
    scores = []
    for i, row in enumerate(matrix):
        hits, actual = row[i], sum(row)
        predicted = sum(r[i] for r in matrix)
        scores.append((hits / predicted if predicted else 0,
                       hits / actual if actual else 0,
                       2 * hits / (actual + predicted) if actual + predicted else 0))
    return sum(row[i] for i, row in enumerate(matrix)) / total, scores


def chart(scores):
    yield '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 245">'
    yield '<rect width="640" height="245" fill="#f5f5ed"/>'
    yield '<g font-family="sans-serif" font-size="17" fill="#183637">'
    yield '<text x="22" y="31">Recall by true label · four-class SVM</text>'
    for i, (label, (_, recall, _)) in enumerate(zip(LABELS, scores)):
        y = 54 + i * 46
        yield f'<text x="22" y="{y+18}">{escape(label)}</text>'
        for width, colour in [(360, '#dde4dd'), (360 * recall, '#14695e' if i < 3 else '#b94e28')]:
            yield f'<rect x="150" y="{y}" width="{width:.2f}" height="24" fill="{colour}"/>'
        yield f'<text x="534" y="{y+18}">{recall:.1%}</text>'
    yield '</g></svg>'


if __name__ == '__main__':
    from pathlib import Path
    accuracy, scores = evaluate(COUNTS)
    for name, (precision, recall, f1) in zip(LABELS, scores):
        print(f'{name:14} precision {precision:.3f}  recall {recall:.3f}  F1 {f1:.3f}')
    print(f'Accuracy {accuracy:.4f}  Macro F1 {sum(s[2] for s in scores)/len(scores):.4f}')
    Path('recall.svg').write_text('\n'.join(chart(scores))+'\n', encoding='utf-8')

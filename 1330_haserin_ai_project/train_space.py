# 모델 파인 튜닝하기 (이미지 분류 모델)

import os
import torch
from PIL import Image
from torchvision import transforms
from transformers import AutoImageProcessor, AutoModelForImageClassification

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
dataset_dir = os.path.join(BASE_DIR, "dataset")

# 0: pororo, 1: crong, 2: poby
class_names = ["Planet", "Dust", "Asteroid", "Galaxy"]

# 데이터 증강하기
augment = transforms.Compose([
    transforms.RandomHorizontalFlip(),                      # 좌우 뒤집기 (50% 확률)
    transforms.RandomRotation(15),                          # -15 ~ 15도 회전
    # 원본 면적의 70~100% 영역을 무작위로 잘라 224×224로 변환
    transforms.RandomResizedCrop(224, scale=(0.7, 1.0)),
    transforms.ColorJitter(brightness=0.3, contrast=0.3),   # 밝기, 대비 변화
])

train_images, train_labels = [], []
test_images, test_labels = [], []

for label, name in enumerate(class_names):
    folder = os.path.join(dataset_dir, name)                # dataset/pororo
    files = sorted(
        file for file in os.listdir(folder)
        if file.lower().endswith((".jpg", ".jpeg", ".png"))
    )

    for i, file in enumerate(files):
        image = Image.open(os.path.join(folder, file)).convert(
            "RGB")   # 흑백, 투명 사진도 RGB 로 통일

        if i < len(files) - 5:                              # 학습용 데이터
            train_images.append(image)                      # 원본
            train_labels.append(label)
            for _ in range(4):                              # 원본 1장당 증강본 4장 추가
                train_images.append(augment(image))
                train_labels.append(label)
        else:                                               # 평가용 데이터
            test_images.append(image)
            test_labels.append(label)

train_labels = torch.tensor(train_labels)
test_labels = torch.tensor(test_labels)

print(f"학습용 {len(train_images)}장 / 평가용 {len(test_images)}장")

model_name = "google/vit-base-patch16-224"

processor = AutoImageProcessor.from_pretrained(model_name)
model = AutoModelForImageClassification.from_pretrained(
    model_name,
    num_labels=4,
    id2label={
        0: "Planet",
        1: "Dust",
        2: "Asteroid",
        3: "Galaxy"
    },
    label2id={
        "Planet": 0,
        "Dust": 1,
        "Asteroid": 2,
        "Galaxy": 3
    },
    ignore_mismatched_sizes=True,
)

train_inputs = processor(train_images, return_tensors="pt")
test_inputs = processor(test_images, return_tensors="pt")

def predict(inputs):
    model.eval()                                            # 평가 모드
    with torch.no_grad():                                   # 학습하지 않고 예측만 하기
        # 모든 사진 숫자를 한 번에 모델에 넣고 분류 점수(logits)만 꺼내기
        logits = model(pixel_values=inputs["pixel_values"]).logits
    return logits.argmax(dim=1)                             # 점수가 높은 쪽을 선택


def accuracy(inputs, labels):
    return (predict(inputs) == labels).float().mean().item()


print()
print("[학습 전]")
print(f"학습용 정확도 : {accuracy(train_inputs, train_labels):.0%}")
print(f"평가용 정확도 : {accuracy(test_inputs, test_labels):.0%}")

for parameter in model.vit.parameters():
    parameter.requires_grad = False

# 옵티마이저 생성 : model.classifier.parameters() = 학습으로 고쳐질 모델의 모든 값, lr = 학습률
optimizer = torch.optim.AdamW(model.classifier.parameters(), lr=1e-3)

print()
print("[학습]")
for epoch in range(1, 11):
    model.train()                                           # 학습 모드
    order = torch.randperm(len(train_labels))               # 순서 섞기

    for i in range(0, len(order), 8):                       # 8장씩 묶어서 학습 (batch)
        batch = order[i:i + 8]
        # 정답(labels)를 함께 넣으면 모델이 예측 점수(logits)와 함께 오차(loss)도 계산해줌
        outputs = model(
            pixel_values=train_inputs["pixel_values"][batch],
            labels=train_labels[batch],
        )
        loss = outputs.loss

        optimizer.zero_grad()                               # 이전 기울기 지우기
        loss.backward()                                     # 기울기 계산
        optimizer.step()                                    # 값 고치기

    print(f"epoch {epoch:2d} | loss = {loss.item():.3f}")
    # -> 반복할수록 loss 가 줄어들면 학습이 잘 되고 있는 것

print()
print("[학습 후]")
print(f"학습용 정확도 : {accuracy(train_inputs, train_labels):.0%}")
print(f"평가용 정확도 : {accuracy(test_inputs, test_labels):.0%}")
save_dir = os.path.join(BASE_DIR, "model", "space_image")

model.save_pretrained(save_dir)
processor.save_pretrained(save_dir)

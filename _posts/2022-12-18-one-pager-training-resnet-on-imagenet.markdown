---
layout: post
image: /public/img/posts/resnet50.svg
title:  "Train Resnet50 on ImageNet with PyTorch"
subtitle: >
  Follow one complete PyTorch training loop: prepare images, start with a
  ResNet-50 that already has learned weights, and update it on ImageNet.
description: "A single-file training example for ResNet-50 on ImageNet, with an explanation of the training loop and the original Docker setup."
date:   2022-12-18 10:05:45
categories:
- software
tags:
- machinelearning
- deeplearning
comments: true
---

The goal is to show the smallest useful training loop I can read end to end. PyTorch is the machine-learning library, **ResNet-50** is the image classifier, and **ImageNet** is the labeled image collection. Starting with **pretrained weights**, or parameters learned in a previous run, lets us see how to continue training an existing model rather than starting with random values. This example prints training loss; it does not measure held-out accuracy.

Here is the 2022 training script.

```python
import torch
import torchvision
import torchvision.transforms as transforms

# Set device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Set hyperparameters
num_epochs = 10
batch_size = 64
learning_rate = 0.001

# Initialize transformations for data augmentation
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.RandomHorizontalFlip(),
    transforms.RandomVerticalFlip(),
    transforms.RandomRotation(degrees=45),
    transforms.ColorJitter(brightness=0.5, contrast=0.5, saturation=0.5, hue=0.5),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

# Load the ImageNet Object Localization Challenge dataset
train_dataset = torchvision.datasets.ImageFolder(
    root='/kaggle/input/imagenet-object-localization-challenge/ILSVRC/Data/CLS-LOC/train', 
    transform=transform
)

train_loader = torch.utils.data.DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=2)

# Load the ResNet50 model
model = torchvision.models.resnet50(pretrained=True)

# Parallelize training across multiple GPUs
model = torch.nn.DataParallel(model)

# Set the model to run on the device
model = model.to(device)

# Define the loss function and optimizer
criterion = torch.nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)

# Train the model...
for epoch in range(num_epochs):
    for inputs, labels in train_loader:
        # Move input and label tensors to the device
        inputs = inputs.to(device)
        labels = labels.to(device)

        # Zero out the optimizer
        optimizer.zero_grad()

        # Forward pass
        outputs = model(inputs)
        loss = criterion(outputs, labels)

        # Backward pass
        loss.backward()
        optimizer.step()

    # Print the loss for every epoch
    print(f'Epoch {epoch+1}/{num_epochs}, Loss: {loss.item():.4f}')

print(f'Finished Training, Loss: {loss.item():.4f}')
```

The script takes ten passes through the training data. Adam is the rule that adjusts the learned parameters, and the learning rate of `0.001` is its step-size setting. The script selects a graphics processing unit (GPU) if PyTorch can use one through CUDA, NVIDIA’s device-computing interface. Otherwise it selects the CPU.

Note that the code is adjusted to run with [ImageNet Object Localization Challenge on Kaggle](https://www.kaggle.com/competitions/imagenet-object-localization-challenge/overview). You may check some results in the notebook [Train Resnet50 on Imagenet with PyTorch](https://www.kaggle.com/code/moiseevigor/train-resnet50-on-imagenet-with-pytorch).

## Expanded explanation of each training step

### Import the necessary PyTorch modules:

```python
import torch
import torchvision
import torchvision.transforms as transforms
```

- `torch` provides tensors (numerical arrays) and the operations that work on them
- `torchvision` provides utilities for loading and preprocessing image data
- `torchvision.transforms` is a submodule of `torchvision` that provides functions for performing image preprocessing

### Set the device to use for training:

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
```

This line sets the device variable to "cuda" if a GPU is available, otherwise it sets it to "cpu". The model and tensors will be moved to this device later in the code.

### Prepare transformations for data augmentation

```python
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.RandomHorizontalFlip(),
    transforms.RandomVerticalFlip(),
    transforms.RandomRotation(degrees=45),
    transforms.ColorJitter(brightness=0.5, contrast=0.5, saturation=0.5, hue=0.5),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])
```

The transformations resize and crop the images, flip or rotate some examples, adjust colors, and convert the result to a numerical array. These artificial variations are called **data augmentation**. Then `transforms.Normalize` standardizes the three color channels using two sets of numbers:

- `[0.485, 0.456, 0.406]` - the mean of the data along each channel (i.e., the red, green, and blue channels for an image).
- `[0.229, 0.224, 0.225]` - the standard deviation of the data along each channel.

These exact values are used for normalizing data for models that have been pre-trained on the ImageNet dataset. They are based on the statistics of the ImageNet dataset, which consists of a large number of natural images.

### Load the ImageNet dataset:

```python
train_dataset = torchvision.datasets.ImageFolder(
    root='/kaggle/input/imagenet-object-localization-challenge/ILSVRC/Data/CLS-LOC/train', 
    transform=transform
)
```
This line loads the ImageNet dataset in Kaggle's format and applies all transformations defined above.

### Create a dataloader for the dataset:
```python
train_loader = torch.utils.data.DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=2)
```
The loader groups examples into batches, or sets of images processed together. `batch_size` sets the number of examples in each batch, `shuffle` changes the order each pass, and `num_workers` sets the number of separate processes that prepare the data.

> The right number of workers depends on how quickly the CPU and storage can supply images. Use CPU count (`os.cpu_count()` or `multiprocessing.cpu_count()`) as a clue, then compare actual throughput and memory use.

### Load the Resnet50 model:
```python
model = torchvision.models.resnet50(pretrained=True)
```

This line uses the `torchvision.models.resnet50` function to load the Resnet50 model, with the pretrained parameter set to `True` to use the pretrained weights.

### Parallelize training across multiple GPUs

```python
model = torch.nn.DataParallel(model)
```

`torch.nn.DataParallel` wraps a model and splits the input across available GPUs, then it replicates the model on each GPU. The model is then run in parallel on each GPU, with the results from each GPU being collected and concatenated together. Splitting the batch can speed up training, but copying and collecting results adds overhead. The script does not measure the speedup.

### Move the model to the device:

```python
model.to(device)
```

This line moves the model and its parameters to the device specified earlier.

### Set the loss function and optimizer:
```python
criterion = torch.nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
```

Cross-entropy is the error measure for the classification step; it penalizes giving the correct class too little probability. Adam receives the model parameters and uses their gradients, which describe how changing those parameters would change the error.

### Train the model:

```python
for epoch in range(num_epochs):
    for inputs, labels in train_loader:
        # Move input and label tensors to the device
        inputs = inputs.to(device)
        labels = labels.to(device)

        # Zero out the optimizer
        optimizer.zero_grad()

        # Forward pass
        outputs = model(inputs)
        loss = criterion(outputs, labels)

        # Backward pass
        loss.backward()
        optimizer.step()

    # Print the loss for every epoch
    print(f'Epoch {epoch+1}/{num_epochs}, Loss: {loss.item():.4f}')
```

This block of code trains the model for 10 epochs. An epoch is a complete pass through the training data.

In each epoch, the code iterates over the dataloader, which yields batches of inputs and labels. The inputs and labels are moved to the device, and the gradients are zeroed using the `optimizer.zero_grad()` method. 

<blockquote>
During the training process, gradients of the model's parameters are computed using backpropagation, which involves propagating the loss gradient back through the model's layers to compute the gradients of the model's parameters. These gradients are used to update the model's parameters using the optimizer's update rule. <br/><br/>

However, if you don't zero gradients before each training step, gradients will accumulate and the update rule will be based on the sum of the gradients over all previous training steps. This can cause the model's parameters to oscillate or diverge, leading to poor convergence and potentially poor model performance. <br/><br/>

By calling <code>optimizer.zero_grad()</code> before each training step, you reset the gradients of the model's parameters to zero, ensuring that the update rule is based only on the gradients of the current training step.
</blockquote>

In the forward pass the model produces **logits**, its scores for each category before conversion to probabilities. The loss compares those scores with the labels. Then `loss.backward()` computes gradients, and `optimizer.step()` uses them to update the parameters.

## Training environment with Docker

```dockerfile
FROM pytorch/pytorch

# Install additional dependencies
RUN apt-get update && apt-get install -y \
    wget \
    unzip

# Copy Kaggle credentials 
RUN mkdir -p /root/.kaggle
ADD kaggle.json /root/.kaggle

# Install Kaggle toolchain and download imagenet 
# Remember to join competition https://www.kaggle.com/c/imagenet-object-localization-challenge
RUN pip install -q kaggle
RUN kaggle competitions download -c imagenet-object-localization-challenge
RUN unzip imagenet-object-localization-challenge.zip -d /kaggle/input/imagenet-object-localization-challenge

# Download pretrained model and store in the image layer 
# Available at the path /root/.cache/torch/
RUN python -c "import torchvision; model = torchvision.models.resnet50(pretrained=True)"

# Copy the code
COPY resnet50.py /app/

# Set the working directory
WORKDIR /app

# Run the code
CMD ["python", "resnet50.py"]
```

This `Dockerfile` is based on the `pytorch/pytorch` image, which provides all necessary dependencies for running PyTorch programs with GPU acceleration.

The `Dockerfile` installs `wget` and `unzip` utilities, which are needed to download the ImageNet dataset. It then downloads the dataset and extracts images to `/kaggle/input/imagenet-object-localization-challenge`, the path the training script reads.

Next, the Dockerfile copies the `resnet50.py` file, which should contain the code for training the ResNet50 model, to the `/app` directory. It then sets the working directory to /app and specifies that the `python resnet50.py` command should be run when the container is started.

The archived recipe puts a Kaggle credential file into an image layer. Do not publish an image built this way or commit the credential file. The intended download source is the [ImageNet Object Localization Challenge on Kaggle](https://www.kaggle.com/competitions/imagenet-object-localization-challenge/data). Here is the [local directory structure](https://github.com/moiseevigor/moiseevigor.github.io/tree/master/_code_examples/2022-12-18-one-pager-training-resnet-on-imagenet)

```
➜  2022-12-18-one-pager-training-resnet-on-imagenet git:(master) ✗ tree
.
├── .gitignore
├── Dockerfile
├── kaggle.json
├── resnet50.py
└── README.md
```

To build the Docker image, the packaged environment from which a container runs, the original example uses this command:

```bash
docker build -t resnet50 .
```

This will build the Docker container and tag it with the name "resnet50".

To run the container, you can use the following command:

```bash
docker run --gpus all -it resnet50
```

This will run the container with access to all available GPUs and start the container in interactive mode.

This will start the training of the ResNet50 model on the ImageNet dataset. You should see the running loss printed to the console as the training progresses.

I hope this helps! Let me know if you have any questions.



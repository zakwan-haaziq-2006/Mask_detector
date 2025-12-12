
import torch.nn as nn

class MyCNN(nn.Module):
  def __init__(self,num_channel):
    super().__init__()


    self.features = nn.Sequential(
        nn.Conv2d(num_channel,32,3,1,'same'),
        nn.BatchNorm2d(32),
        nn.ReLU(),
        nn.Dropout2d(0.3),
        nn.MaxPool2d(2,2),


        nn.Conv2d(32,64,3,1,'same'),
        nn.BatchNorm2d(64),
        nn.ReLU(),
        nn.Dropout(0.4),
        nn.MaxPool2d(2,2),


        nn.Conv2d(64,128,3,1,'same'),
        nn.BatchNorm2d(128),
        nn.ReLU(),
        nn.Dropout(0.3),
        nn.MaxPool2d(2,2)
    )


    self.classifier = nn.Sequential(
        nn.Flatten(),
        nn.Linear(128*16*16,128),
        nn.BatchNorm1d(128),
        nn.ReLU(),
        nn.Dropout(0.3),

        nn.Linear(128,32),
        nn.BatchNorm1d(32),
        nn.ReLU(),
        nn.Dropout(0.2),

        nn.Linear(32,1),
    )

  def forward(self,feature):
    out = self.features(feature)
    out = self.classifier(out)
    return out
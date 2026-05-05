import pandas as pd
import numpy as np
def entropy(column):
    _, counts = np.unique(column, return_counts=True)
    total = sum(counts)
    ent = 0
    for count in counts:
        p = count / total
        ent -= p * np.log2(p)
    return ent
def information_gain(data, feature, target):
    total_entropy = entropy(data[target])
    weighted_entropy = 0
    for value in data[feature].unique():
        subset = data[data[feature] == value]
        weight = len(subset) / len(data)
        weighted_entropy += weight * entropy(subset[target])
    return total_entropy - weighted_entropy
data = pd.DataFrame({
    'Outlook': ['Sunny','Sunny','Overcast','Rain','Rain','Rain','Overcast',
                'Sunny','Sunny','Rain','Sunny','Overcast','Overcast','Rain'],
    'Temperature': ['Hot','Hot','Hot','Mild','Cool','Cool','Cool',
                    'Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
    'Humidity': ['High','High','High','High','Normal','Normal','Normal',
                 'High','Normal','Normal','Normal','High','Normal','High'],
    'Wind': ['Weak','Strong','Weak','Weak','Weak','Strong','Strong',
             'Weak','Weak','Weak','Strong','Strong','Weak','Strong'],
    'PlayTennis': ['No','No','Yes','Yes','Yes','No','Yes',
                   'No','Yes','Yes','Yes','Yes','Yes','No']
})
features = ['Outlook', 'Temperature', 'Humidity', 'Wind']
for feature in features:
    print(feature, ":", round(information_gain(data, feature, 'PlayTennis'), 3))
# requirements.txt:
# tensorflow
# scikit-learn
# numpy

import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Embedding, LSTM, Bidirectional, TimeDistributed, Dense, Dropout
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.model_selection import train_test_split
from datetime import datetime
from io import StringIO
import json
import os
import csv


# --- PART 1: DATA PREPARATION ---

def prepare_data():
    """Prepares and vectorizes the training data."""
    print("--- Preparing Data ---")

    # 1. Define raw data and labels
    # This dataset is crucial. It teaches the model the patterns.
    raw_dates = []
    raw_labels = []
    with open("date_set.csv", mode='r', encoding='utf-8') as csv_file:
        csv_reader = csv.reader(csv_file)
        # list_of_rows = [row for row in csv_reader]
        for row in csv_reader:
            raw_dates.append(row[0])
            raw_labels.append("".join(row[1:]))

    print("cp1")


    """
    raw_dates = [
        # North American Default (MM-DD-YYYY)
        "04-25-2024",  # Unambiguous MM-DD
        "05-06-2005",  # Ambiguous, label as default MM-DD
        "12-01-2022",  # Ambiguous, label as default MM-DD
        "11-25-2026",  # Unambiguous MM-DD
        "05-11-2007",  # Ambiguous, label as default MM-DD
        "11-01-2008",  # Ambiguous, label as default MM-DD
        "04-31-2024",  # Unambiguous MM-DD
        "01-07-1995",  # Ambiguous, label as default MM-DD
        "12-12-2002",  # Ambiguous, label as default MM-DD
        "09-13-2007",  # Unambiguous MM-DD
        "07-09-1989",  # Ambiguous, label as default MM-DD
        "19-09-1996",  # Ambiguous, label as default MM-DD

        # International / Logical Exception (DD-MM-YYYY)
        "13-05-2005",  # Unambiguous DD-MM (day > 12)
        "28-02-2010",  # Unambiguous DD-MM (day > 12)
        "15-1-2009",  # Unambiguous DD-M (day > 12)
        "15-07-2025",  # Unambiguous DD-MM (day > 12)
        "29-02-2028",  # Unambiguous DD-MM (day > 12)
        "15-9-2018",  # Unambiguous DD-M (day > 12)
        "17-05-1995",  # Unambiguous DD-MM (day > 12)
        "31-01-2015",  # Unambiguous DD-MM (day > 12)
        "23-1-2019",  # Unambiguous DD-M (day > 12)
        "31-05-2013",  # Unambiguous DD-MM (day > 12)
        "28-02-2011",  # Unambiguous DD-MM (day > 12)
        "30-9-2019",  # Unambiguous DD-M (day > 12)

        # Text-based month formats
        "2024-aug-06",
        "2013'may-30",
        "2019 dec/21",
        "2093,jan 06",
        "2024-mar-06",
        "2013'apr-30",
        "2019 jul/21",
        "2093,may 06",
        "2024-sep-06",
        "2013'nov-30",
        "2019 feb/21",
        "2093,jun 06",

        # Other varied formats
        "01-08-2031",  # DD-MM-YYYY
        "5-3-2060"  # D-M-YYYY
    ]

    raw_labels = [
        # Labels for North American Default
        "MM-DD-YYYY",
        "MM-DD-YYYY",  # Enforce the default for ambiguity
        "MM-DD-YYYY",  # Enforce the default for ambiguity
        "MM-DD-YYYY",
        "MM-DD-YYYY",  # Enforce the default for ambiguity
        "MM-DD-YYYY",  # Enforce the default for ambiguity
        "MM-DD-YYYY",
        "MM-DD-YYYY",  # Enforce the default for ambiguity
        "MM-DD-YYYY",  # Enforce the default for ambiguity
        "MM-DD-YYYY",
        "MM-DD-YYYY",  # Enforce the default for ambiguity
        "MM-DD-YYYY",  # Enforce the default for ambiguity

        # Labels for International / Logical Exception
        "DD-MM-YYYY",
        "DD-MM-YYYY",
        "DD-M-YYYY",
        "DD-MM-YYYY",
        "DD-MM-YYYY",
        "DD-M-YYYY",
        "DD-MM-YYYY",
        "DD-MM-YYYY",
        "DD-M-YYYY",
        "DD-MM-YYYY",
        "DD-MM-YYYY",
        "DD-M-YYYY",

        # Labels for Text-based formats
        "YYYY-MMM-DD",
        "YYYY'MMM-DD",
        "YYYY MMM/DD",
        "YYYY,MMM DD",
        "YYYY-MMM-DD",
        "YYYY'MMM-DD",
        "YYYY MMM/DD",
        "YYYY,MMM DD",
        "YYYY-MMM-DD",
        "YYYY'MMM-DD",
        "YYYY MMM/DD",
        "YYYY,MMM DD",



        # Labels for other formats
        "DD-MM-YYYY",
        "D-M-YYYY"
    ]
    """

    """
    def expand_labels(label_str):
        expanded = []
        i = 0
        while i < len(label_str):
            if label_str[i:i + 4] in ['YYYY', 'MMMM']:
                token = label_str[i:i + 4]
                expanded.extend([token[0]] * 4)
                i += 4
            elif label_str[i:i + 3] == 'MMM':
                expanded.extend(['M', 'M', 'M'])
                i += 3
            elif label_str[i:i + 2] in ['DD', 'MM']:
                expanded.extend([label_str[i], label_str[i]])
                i += 2
            else:
                expanded.append('S' if label_str[i] not in 'DMY' else label_str[i])
                i += 1
        return expanded
    """

    def expand_labels(label_str): #label setup for result
        expanded = []
        for i in label_str:
            if i not in "dmy":
                expanded.append("S")
            else:
                expanded.append(i)
        """        
        i = 0
        while i < len(label_str):
            if label_str[i:i + 4] in ['YYYY', 'MMMM']:
                token = label_str[i:i + 4]
                expanded.extend([token[0]] * 4)
                i += 4
            elif label_str[i:i + 3] == 'MMM':
                expanded.extend(['M', 'M', 'M'])
                i += 3
            elif label_str[i:i + 2] in ['DD', 'MM']:
                expanded.extend([label_str[i], label_str[i]])
                i += 2
            else:
                expanded.append('S' if label_str[i] not in 'DMY' else label_str[i])
                i += 1
        """
        return expanded

    # Normalize to lowercase and prepare sequences
    dates = [list(d.lower()) for d in raw_dates]
    labels = [expand_labels(l) for l in raw_labels]

    # 2. Create Vocabularies with <PAD> and <UNK>, to fill up spaces for shorter and letter never encounter
    PAD_TOKEN, UNK_TOKEN = '<PAD>', '<UNK>'
    all_chars = sorted(list(set(char for date in dates for char in date)))     # list of letter appeared

    char_to_int = {char: i + 2 for i, char in enumerate(all_chars)}
    char_to_int[PAD_TOKEN] = 0
    char_to_int[UNK_TOKEN] = 1  #give all character, PAD, UNK a represented number
    int_to_char = {i: char for char, i in char_to_int.items()}  # swap position
    char_vocab_size = len(char_to_int)    # number of character

    all_labels = sorted(list(set(label for label_list in labels for label in label_list))) #list of DMYS label
    label_to_int = {label: i for i, label in enumerate(all_labels)}   #Assign a number for all DMYS letter
    int_to_label = {i: label for label, i in label_to_int.items()}    #SWAP
    num_labels = len(label_to_int) #number of types of label

    # 3. Integer encode and Pad sequences
    X = [[char_to_int.get(c, char_to_int[UNK_TOKEN]) for c in date] for date in dates] #encode input to assigned number
    y = [[label_to_int[label] for label in label_list] for label_list in labels] #encode output to assigned number

    max_len = max(len(seq) for seq in X)   #Max length of input/output

    X_padded = pad_sequences(X, maxlen=max_len, padding='post', value=char_to_int[PAD_TOKEN]) # pad all shorter input to match max length
    y_padded = pad_sequences(y, maxlen=max_len, padding='post', value=label_to_int['S'])  #pad all shorter utput to match max length

    y_categorical = tf.keras.utils.to_categorical(y_padded, num_classes=num_labels) #Make output one hot

    # 4. Split data
    X_train, X_test, y_train, y_test = train_test_split(X_padded, y_categorical, test_size=0.2, random_state=42)

    print(f"Max sequence length: {max_len}")
    print(f"Character vocabulary size: {char_vocab_size}")
    print(f"Number of labels: {num_labels}")

    # Return everything needed for training and saving
    return (X_train, y_train, X_test, y_test,
            char_to_int, int_to_label, max_len, char_vocab_size, num_labels)


# --- PART 2: MODEL BUILDING & TRAINING ---

def build_model(char_vocab_size, num_labels, max_len):
    """Builds and compiles the Bi-LSTM model."""
    model = Sequential([
        Embedding(input_dim=char_vocab_size, output_dim=64, input_length=max_len, mask_zero=True), #embedding each input letter t
        Bidirectional(LSTM(128, return_sequences=True)),
        Dropout(0.5),
        Bidirectional(LSTM(128, return_sequences=True)),
        TimeDistributed(Dense(num_labels, activation='softmax'))
    ])
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model


def train_model(X_train, y_train, X_test, y_test, char_vocab_size, num_labels, max_len):
    """Trains the model."""
    print("\n--- Building and Training Model ---")
    model = build_model(char_vocab_size, num_labels, max_len)
    model.summary()

    # In a real scenario, you'd use more epochs and have much more data
    history = model.fit(X_train, y_train, batch_size=4, epochs=150, validation_data=(X_test, y_test), verbose=0)

    loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"Training complete. Test Accuracy: {accuracy:.4f}")
    return model


# --- PART 3: SAVING ARTIFACTS ---

def save_artifacts(model, char_to_int, int_to_label, max_len):
    """Saves the model and preprocessing data."""
    print("\n--- Saving Model and Artifacts ---")

    # Define filenames
    model_file = 'date_parser_model.h5'
    artifacts_file = 'date_parser_artifacts.json'

    # Save Keras model
    model.save(model_file)

    # Save preprocessing data
    artifacts = {
        'char_to_int': char_to_int,
        'int_to_label': {int(k): v for k, v in int_to_label.items()},  # Ensure keys are JSON-compatible
        'max_len': max_len
    }
    with open(artifacts_file, 'w') as f:
        json.dump(artifacts, f)

    print(f"Model saved to {model_file}")
    print(f"Artifacts saved to {artifacts_file}")


# --- PART 4: INFERENCE / DEPLOYMENT LOGIC ---

def load_artifacts():
    """Loads the model and preprocessing data."""
    print("\n--- Loading Model and Artifacts for Inference ---")
    model_file = 'date_parser_model.h5'
    artifacts_file = 'date_parser_artifacts.json'

    if not os.path.exists(model_file) or not os.path.exists(artifacts_file):
        raise FileNotFoundError("Model or artifacts not found. Please run the training process first.")

    model = load_model(model_file)
    with open(artifacts_file, 'r') as f:
        artifacts = json.load(f)

    # Convert string keys from JSON back to integers
    artifacts['int_to_label'] = {int(k): v for k, v in artifacts['int_to_label'].items()}

    print("Loading complete.")
    return model, artifacts


def predict_raw_parts(date_str, model, artifacts):
    """Uses the LSTM to get a raw prediction of date parts."""
    char_to_int = artifacts['char_to_int']
    int_to_label = artifacts['int_to_label']
    max_len = artifacts['max_len']
    UNK_TOKEN_INT = char_to_int['<UNK>']

    # Preprocess the input string
    processed_str = date_str.lower()
    tokenized = [char_to_int.get(c, UNK_TOKEN_INT) for c in list(processed_str)]
    padded = pad_sequences([tokenized], maxlen=max_len, padding='post')

    # Get model prediction
    prediction = model.predict(padded, verbose=0)
    indices = np.argmax(prediction, axis=-1)[0]
    labels = [int_to_label.get(i, 'S') for i in indices[:len(processed_str)]]

    # Extract parts based on predicted labels
    day = "".join([c for c, l in zip(processed_str, labels) if l == 'd'])
    month = "".join([c for c, l in zip(processed_str, labels) if l == 'm'])
    year = "".join([c for c, l in zip(processed_str, labels) if l == 'y'])

    return day, month, year


def parse_and_validate_date(date_str, model, artifacts):
    """
    The final, robust parser using the hybrid LSTM + Rules approach.
    """
    print(f"\n--- Parsing '{date_str}' ---")

    # 1. Get the LSTM's best guess
    day_str, month_str, year_str = predict_raw_parts(date_str, model, artifacts)
    print(f"LSTM Guess -> Day: '{day_str}', Month: '{month_str}', Year: '{year_str}'")

    # 2. Validate and correct the guess
    try:
        d = int(day_str)
        m = int(month_str)
        y = int(year_str)
    except (ValueError, TypeError):
        print("Result: FAILED (LSTM could not extract valid numbers)")
        return None

    try:
        # First attempt: Trust the LSTM's prediction
        dt_obj = datetime(y, m, d)
        print(f"Result: SUCCESS -> {dt_obj.strftime('%Y-%m-%d')}")
        return dt_obj
    except ValueError:
        print("Validation failed on first attempt. Trying to swap Day and Month...")
        try:
            # Second attempt: Swap day and month
            dt_obj = datetime(y, d, m)
            print(f"Result: SUCCESS after swap -> {dt_obj.strftime('%Y-%m-%d')}")
            return dt_obj
        except ValueError:
            print("Result: FAILED (Invalid date even after swapping)")
            return None


# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # 1. Prepare data and train the model
    (X_train, y_train, X_test, y_test,
     char_to_int, int_to_label, max_len, char_vocab_size, num_labels) = prepare_data()

    trained_model = train_model(X_train, y_train, X_test, y_test, char_vocab_size, num_labels, max_len)

    # 2. Save the results
    save_artifacts(trained_model, char_to_int, int_to_label, max_len)

    # 3. Load artifacts and run inference on test cases
    # This simulates how you would use it in a real application
    inference_model, inference_artifacts = load_artifacts()

    test_cases = [
        "05-06-2005",  # Ambiguous, should default to MM-DD
        "13-05-2005",  # Unambiguous, should be DD-MM
        "2025'mar-17",  # Text month
        "2099, jan 1",  # Text month with space
        "31-12-2021",  # Unambiguous DD-MM
        "99-99-9999",  # Invalid date
        "Some random text"  # Should fail gracefully
    ]

    for case in test_cases:
        parse_and_validate_date(case, inference_model, inference_artifacts)
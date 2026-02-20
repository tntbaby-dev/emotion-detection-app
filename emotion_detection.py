import requests

def emotion_detector(text_to_analyse):
    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    input_json = {
        "raw_document": {
            "text": text_to_analyse
        }
    }

    try:
        response = requests.post(url, json=input_json, headers=headers, timeout=10)
        response.raise_for_status()
        formatted_response = response.json()

        emotions = formatted_response["emotionPredictions"][0]["emotion"]

        anger = emotions["anger"]
        disgust = emotions["disgust"]
        fear = emotions["fear"]
        joy = emotions["joy"]
        sadness = emotions["sadness"]

        emotion_scores = {
            "anger": anger,
            "disgust": disgust,
            "fear": fear,
            "joy": joy,
            "sadness": sadness
        }

        dominant_emotion = max(emotion_scores, key=emotion_scores.get)

        return (
    f"For the given statement, the system response is "
    f"'anger': {anger}, 'disgust': {disgust}, "
    f"'fear': {fear}, 'joy': {joy} and 'sadness': {sadness}. "
    f"The dominant emotion is '{dominant_emotion}'."
)

    except (requests.exceptions.RequestException, KeyError, IndexError, TypeError):
        return "Invalid text! Please try again."
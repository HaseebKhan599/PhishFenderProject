# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import joblib
# import pandas as pd

# app = Flask(__name__)
# CORS(app)

# # Load the trained model
# model = joblib.load('random_forest_model.pkl')

# # Define the feature names based on your preprocessed dataset
# feature_names = [
#     'length_url', 'length_hostname', 'ip', 'nb_dots', 'nb_hyphens', 'nb_at', 'nb_qm', 'nb_and', 'nb_or',
#     'nb_eq', 'nb_slash', 'nb_star', 'nb_colon', 'nb_comma', 'nb_semicolumn', 'nb_dollar', 'nb_space',
#     'nb_www', 'nb_com', 'nb_dslash', 'http_in_path', 'https_token', 'ratio_digits_url', 'ratio_digits_host',
#     'punycode', 'port', 'tld_in_path', 'tld_in_subdomain', 'abnormal_subdomain', 'nb_subdomains', 'prefix_suffix',
#     'random_domain', 'shortening_service', 'path_extension', 'nb_redirection', 'length_words_raw', 'char_repeat',
#     'shortest_word_length', 'longest_word_length', 'phish_hints', 'domain_in_brand', 'domain_with_copyright',
#     'whois_registered_domain', 'domain_registration_length', 'domain_age', 'web_traffic', 'dns_record', 'google_index',
#     'page_rank', 'nb_underscore', 'nb_tilde', 'nb_percent', 'nb_external_redirection', 'shortest_words_raw',
#     'shortest_word_host', 'shortest_word_path', 'longest_words_raw', 'longest_word_host', 'longest_word_path',
#     'avg_words_raw', 'avg_word_host', 'avg_word_path', 'brand_in_subdomain', 'brand_in_path', 'suspicious_tld',
#     'statistical_report', 'nb_hyperlinks', 'ratio_intHyperlinks', 'ratio_extHyperlinks', 'ratio_nullHyperlinks',
#     'nb_extCSS', 'ratio_intRedirection', 'ratio_extRedirection', 'ratio_intErrors', 'ratio_extErrors', 'login_form',
#     'external_favicon', 'links_in_tags', 'submit_email', 'ratio_intMedia', 'ratio_extMedia', 'sfh', 'iframe',
#     'popup_window', 'safe_anchor', 'onmouseover', 'right_clic', 'empty_title', 'domain_in_title'
# ]

# @app.route('/predict', methods=['POST'])
# def predict():
#     # Get the JSON data from the POST request
#     data = request.json

#     # Ensure the input data has all the necessary features
#     input_data = {feature: data.get(feature, 0) for feature in feature_names}
#     df = pd.DataFrame([input_data])

#     # Make prediction
#     prediction = model.predict(df)
#     result = int(prediction[0])

#     print(f"Received data: {data}")
#     print(f"Prediction result: {result}")
#     # Return the result as JSON
#     return jsonify({'prediction': result})

# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load the trained model and feature names
model = joblib.load('random_forest_model.pkl')
feature_names = joblib.load('feature_names.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    input_data = {feature: data.get(feature, 0) for feature in feature_names}
    df = pd.DataFrame([input_data])
    prediction = model.predict(df)
    result = int(prediction[0])
    print(f"Received data: {data}")
    print(f"Prediction result: {result}")
    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(debug=True)

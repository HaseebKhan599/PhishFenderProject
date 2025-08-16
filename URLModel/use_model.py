import joblib
import pandas as pd

# Load the model from the file
loaded_model = joblib.load('random_forest_model.pkl')

# Load the preprocessed dataset to get the correct feature names
preprocessed_data = pd.read_csv('preprocessed_dataset.csv')
feature_names = preprocessed_data.drop(columns=['status']).columns

# Define the new data as a dictionary (replace with your actual data)
new_data_dict = {
    'length_url': [60],
    'length_hostname': [20],
    'ip': [0],
    'nb_dots': [3],
    'nb_hyphens': [1],
    'nb_at': [0],
    'nb_qm': [0],
    'nb_and': [0],
    'nb_or': [0],
    'nb_eq': [0],
    'nb_underscore': [2],
    'nb_tilde': [0],
    'nb_percent': [0],
    'nb_slash': [5],
    'nb_star': [0],
    'nb_colon': [1],
    'nb_comma': [0],
    'nb_semicolumn': [0],
    'nb_dollar': [0],
    'nb_space': [0],
    'nb_www': [0],
    'nb_com': [1],
    'nb_dslash': [1],
    'http_in_path': [0],
    'https_token': [0],
    'ratio_digits_url': [0.1],
    'ratio_digits_host': [0.2],
    'punycode': [0],
    'port': [0],
    'tld_in_path': [0],
    'tld_in_subdomain': [0],
    'abnormal_subdomain': [0],
    'nb_subdomains': [2],
    'prefix_suffix': [1],
    'random_domain': [0],
    'shortening_service': [0],
    'path_extension': [0],
    'nb_redirection': [0],
    'nb_external_redirection': [0],
    'length_words_raw': [10],
    'char_repeat': [0],
    'shortest_words_raw': [2],
    'shortest_word_host': [3],
    'shortest_word_path': [2],
    'longest_words_raw': [8],
    'longest_word_host': [7],
    'longest_word_path': [17],
    'avg_words_raw': [4],
    'avg_word_host': [5],
    'avg_word_path': [7],
    'phish_hints': [0],
    'domain_in_brand': [0],
    'brand_in_subdomain': [0],
    'brand_in_path': [0],
    'suspecious_tld': [0],
    'statistical_report': [0],
    'nb_hyperlinks': [10],
    'ratio_intHyperlinks': [0.3],
    'ratio_extHyperlinks': [0],
    'ratio_nullHyperlinks': [0],
    'nb_extCSS': [1],
    'ratio_intRedirection': [0],
    'ratio_extRedirection': [0],
    'ratio_intErrors': [0],
    'ratio_extErrors': [0.25],
    'login_form': [0],
    'external_favicon': [1],
    'links_in_tags': [100],
    'submit_email': [0],
    'ratio_intMedia': [0],
    'ratio_extMedia': [20],
    'sfh': [0],
    'iframe': [0],
    'popup_window': [0],
    'safe_anchor': [62.5],
    'onmouseover': [0],
    'right_clic': [0],
    'empty_title': [0],
    'domain_in_title': [1],
    'domain_with_copyright': [0],
    'whois_registered_domain': [0],
    'domain_registration_length': [365],
    'domain_age': [1000],
    'web_traffic': [100000],
    'dns_record': [1],
    'google_index': [1],
    'page_rank': [5]
}

# Convert the dictionary to a DataFrame
new_data = pd.DataFrame(new_data_dict)

# Ensure the new data has the same feature columns as the training data
new_data = new_data[feature_names]

# Predict using the loaded model
predictions = loaded_model.predict(new_data)

# Print the predictions
print(predictions)

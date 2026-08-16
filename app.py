from flask import Flask, request, render_template
import joblib
import pandas as pd

# INITIALIZE FLASK APPLICATION
app = Flask(__name__)



# LOAD TRAINED MODEL
model = joblib.load("gradient_boosting_model.pkl")



# HOME ROUTE


@app.route('/')
def home():

    
    voting_data = pd.read_excel("dataset.xlsx",sheet_name="Voting Final")


    countries = sorted(voting_data['Country'].dropna().unique())

    return render_template(
        'index.html',
        prediction_text='',
        voting_result='',
        countries=countries
    )



# PREDICTION ROUTE

@app.route('/predict', methods=['POST'])
def predict():

    try:

        
        
        

        year = int(request.form['Year'])

        artist_gender = request.form['Artist.gender']

        group_solo = request.form['Group.Solo']

        song_in_english = int(request.form['Song.In.English'])

        song_quality = float( request.form['Song.Quality'])

        energy = float(request.form['energy'])

        duration = float(request.form['duration'])

        acousticness = float(request.form['acousticness'])

        danceability = float(request.form['danceability'])

        tempo = float( request.form['tempo'])

        speechiness = float(request.form['speechiness'])

        key = float( request.form['key'])

        liveness = float(request.form['liveness'])

        time_signature = float(request.form['time_signature'])

        mode = float( request.form['mode'])

        loudness = float( request.form['loudness'])

        valence = float(request.form['valence'])

        happiness = float(request.form['Happiness'])


        

        input_data = pd.DataFrame({

            'Year': [year],

            'Song.Quality': [song_quality],

            'energy': [energy],

            'duration': [duration],

            'acousticness': [acousticness],

            'danceability': [danceability],

            'tempo': [tempo],

            'speechiness': [speechiness],

            'key': [key],

            'liveness': [liveness],

            'time_signature': [time_signature],

            'mode': [mode],

            'loudness': [loudness],

            'valence': [valence],

            'Happiness': [happiness]

        })


        

        input_data['Artist.gender_Female'] = (
            1 if artist_gender == 'Female' else 0
        )

        input_data['Artist.gender_Male'] = (
            1 if artist_gender == 'Male' else 0
        )


        input_data['Group.Solo_Solo'] = (
            1 if group_solo == 'Solo' else 0
        )


       

        input_data['Song.In.English_1'] = (
            song_in_english
        )


       

        feature_order = [

            'Year',

            'Song.Quality',

            'energy',

            'duration',

            'acousticness',

            'danceability',

            'tempo',

            'speechiness',

            'key',

            'liveness',

            'time_signature',

            'mode',

            'loudness',

            'valence',

            'Happiness',

            'Artist.gender_Female',

            'Artist.gender_Male',

            'Group.Solo_Solo',

            'Song.In.English_1'

        ]


        input_data = input_data[ feature_order]



        prediction = model.predict(
            input_data
        )[0]


       

        prediction_text = (
            f"Predicted Eurovision Points: "
            f"{prediction:.2f}")

    except Exception as e:

        prediction_text = (
            f"An error occurred: {e}"
        )


    
    voting_data = pd.read_excel(
        "dataset.xlsx",
        sheet_name="Voting Final"
    )

    countries = sorted(voting_data['Country'].dropna().unique() )


    

    return render_template(

        'index.html',

        prediction_text=prediction_text,

        voting_result='',

        countries=countries

    )



# HISTORICAL VOTING BEST FRIEND


@app.route(
    '/voting_history',
    methods=['POST']
)

def voting_history():

    try:

        

        selected_country = request.form['country']


        

        voting_data = pd.read_excel("dataset.xlsx",sheet_name="Voting Final")


        
        country_votes = voting_data[
            voting_data['Country']
            == selected_country
        ]


       

        giver_scores = (

            country_votes

            .groupby('Giver')['Score']

            .sum()

            .sort_values(
                ascending=False
            )

        )


       

        if not giver_scores.empty:

            best_friend = (
                giver_scores.index[0]
            )

            total_score = (
                giver_scores.iloc[0]
            )


            voting_result = (

                f"{best_friend} is the historical "
                f"best friend of {selected_country}, "
                f"giving a total of "
                f"{total_score} points."

            )

        else:

            voting_result = (

                f"No voting history found for "
                f"{selected_country}."

            )


    except Exception as e:

        voting_result = (
            f"An error occurred: {e}"
        )


    

    voting_data = pd.read_excel(

        "dataset.xlsx",

        sheet_name="Voting Final"

    )

    countries = sorted(

        voting_data['Country']
        .dropna()
        .unique()

    )


   

    return render_template(

        'index.html',

        prediction_text='',

        voting_result=voting_result,

        countries=countries

    )






if __name__ == "__main__":

    app.run(
        debug=True
    )
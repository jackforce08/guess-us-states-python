import turtle
import pandas
screen=turtle.Screen()
screen.title("U.S. States Game")
image="blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)


data=pandas.read_csv("50_states.csv")
states=data.state.to_list()
number_of_guessed_states=0
guessed_states=[]
while True:
    answer_state=screen.textinput(title=f"{number_of_guessed_states}/50 States Correct",prompt="What's a state's name?")
    if answer_state=="Exit":
        break
    if answer_state.title() in guessed_states:
        screen.update()
        continue
    if answer_state.title() in states:
        t=turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state.title()]
        t.goto(int(state_data.x.iloc[0]), int(state_data.y.iloc[0]))
        t.write(answer_state.title())
        screen.update()
        guessed_states.append(answer_state.title())
        number_of_guessed_states=len(guessed_states)
        if len(guessed_states)==50:
            break
    else:
        answer_state = screen.textinput(title=f"{number_of_guessed_states}/50 States Correct", prompt="That's not a valid state name. Try again:")
        if answer_state.title() in states:
            t=turtle.Turtle()
            t.hideturtle()
            t.penup()
            state_data = data[data.state == answer_state.title()]
            t.goto(int(state_data.x.iloc[0]), int(state_data.y.iloc[0]))
            t.write(answer_state.title())
            screen.update()
            guessed_states.append(answer_state.title())
            number_of_guessed_states=len(guessed_states)
missing_states = [state for state in states if state not in guessed_states]
new_data = pandas.DataFrame(missing_states)
new_data.to_csv("states_to_learn.csv")
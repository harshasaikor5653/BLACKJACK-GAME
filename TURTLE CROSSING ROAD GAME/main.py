import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# Screen Setup
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

# Objects Setup
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

# Controls
screen.listen()
screen.onkey(player.move, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    # Car Mechanics
    car_manager.create_car()
    car_manager.move_cars()

    # Detect Collision with Car
    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            scoreboard.game_over()

    # Detect Successful Crossing (Level Up)
    if player.ycor() > 280:
        player.goto(0, -280) # Reset player position
        car_manager.level_up()
        scoreboard.increase_level()

screen.exitonclick()

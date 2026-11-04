from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from setup import*

StraightAcceleration(180)
TurnAcceleration(250)
TurnRate(300)
SetSpeed(105)

MoveForward(100)
small_motor.run_angle(25,-26)
MoveBackward(40)
small_motor.run_angle(26,23)
MoveBackward(5)
TurnRight(15)
small_motor.run_angle(20,18)
MoveBackward(15)
MoveBackward(20)
small_motor.run_angle(90,-123)
TurnLeft(20)
MoveForward(214)
TurnRight(60)
MoveForward(5)
TurnLeft(2)
asmall_motor.run_angle(85,-90)
TurnLeft(3)
TurnRight(3)
MoveBackward(20)
asmall_motor.run_angle(200,80)
MoveBackward(25)
TurnLeft(128)
MoveForward(109)
TurnRight(125)
SetSpeed(30)
MoveForward(45)
MoveBackward(6)
SetSpeed(125)
TurnLeft(135)
MoveForward(145)
TurnLeft(45)
MoveForward(159.6)
TurnLeft(30)
MoveForward(1130)

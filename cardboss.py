from card import *


class Boss(Card):
  def __init__(self,image,health,attk,defense, name):
    Card.__init__(self,image,health,attk,defense, name)

  
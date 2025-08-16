from django.db import models


class Player(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255, null= False)
    age = models.IntegerField(null=False)
    trophies = models.IntegerField(null = True)
    fc_raiting = models.IntegerField()
     
    def str(self):
        return f"{self.first_name},{self.last_name}"


class Nationality(models.Model):
    nationality = models.ForeignKey(Player, on_delete=models.CASCADE)

    def str(self):
        return f"{self.nationality}"


class Club(models.Model):
    club_name = models.CharField(max_length = 255, unique=True)
    trophies = models.CharField(max_length=255)
    founded = models.IntegerField(null=True)

    def str(self):
        return f"{self.club_name}"

class Tournaments(models.Model):
    name = models.CharField(max_length=255, unique=True)
    lenght = models.IntegerField()
    club_amount = models.IntegerField(null=False)


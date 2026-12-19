
# we will maintain a map within a map. the root map will have they key of the station - and all activites in that station. activity being checkIn or CheckOut -  which will be the keys in the sub map. 

# core entities - station, activity - type, id, time
# trips - cust_id, entryStation, exitStation, entry_time, exit_time, status = completed
# if trip is a list -> [

import random

class UndergroundSystem:
    def __init__(self):
        self.trips = {}
        self.entryStationIndex = {}
        self.exitStationIndex = {}
        self.customerTripsIndex = {}
        
    def checkIn(self, id: int, stationName: str, t: int) -> None:
        trip_id = random.random()
        self.trips[trip_id] = {
            "cust_id" : id,
            "entryStation" : stationName,
            "entryTime" : t,
            "status" : "incomplete",
            "exitStation": None,
            "exitTime": None
        }

        # update index for fast retireval
        if stationName not in self.entryStationIndex:
            self.entryStationIndex[stationName] = {trip_id}
        else:
            self.entryStationIndex[stationName].add(trip_id)
        
        if id not in self.customerTripsIndex:
            self.customerTripsIndex[id] = {trip_id}
        else:
            self.customerTripsIndex[id].add(trip_id)

        
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        for trip_id in self.customerTripsIndex[id]:
            if self.trips[trip_id]["status"] == "incomplete":
                self.trips[trip_id]["exitStation"] = stationName
                self.trips[trip_id]["exitTime"] = t
                self.trips[trip_id]["status"] = "complete"

                #update index
                if stationName not in self.exitStationIndex:
                    self.exitStationIndex[stationName] = {trip_id}
                else:
                    self.exitStationIndex[stationName].add(trip_id)
            else:
                continue
    
        
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        all_started_trips = self.entryStationIndex[startStation]
        all_ended_trips = self.exitStationIndex[endStation]

        n_trips = 0
        total_time = 0

        for trip_id in all_ended_trips:        
            if trip_id in all_started_trips:
                # both entry and exit stations are the given in this trip
                # check for ordered trip

                if self.trips[trip_id]["entryStation"] == startStation and self.trips[trip_id]["exitStation"] == endStation:
                    trip_time = self.trips[trip_id]["exitTime"] - self.trips[trip_id]["entryTime"]
                    total_time += trip_time
                    n_trips += 1
            else:
                continue
        
        return total_time/n_trips
            


        

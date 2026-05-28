# Name : Kaustubh Kulpe
# Student ID : s3957275
# I have attempted part HD, till the last line of the program specification
# One issue in the code is while displaying the customer booking history, i.e, I have printed the booking information without much formatting
# I faced a lot of issue while maintaining the program as object oriented, because I was using similar logic as assignment 1 and ended up rewriting
# the program over and over again. Another issue I encountered was my bookings object were not resetting and I was getting the same values for different 
# booking. This was solved by passing the record object itself to the bookingtaxi method. This also allowed me to access the methods from Records().
# One additional change from the requirement was that my program can read the ID's for location,rate, etc from the various files, but while writing into the 
# file, it writes the actual name of the ID for example if r3 becomes weekends.
# I felt that this would be good feature, as the user could directly view the data from booking file.

import sys

class Customer:
    customerID = None
    customerName = ""

    def __init__(self, customerID = None, customerName = "", totalamountspent = 0.0):
        self.customerID = customerID
        self.customerName = customerName
        self.totalamountspent = totalamountspent

    def get_id(self):
        return self.customerID
    
    def get_name(self):
        return self.customerName
    
    def set_name(self, customerName):
        self._customerName = customerName
    
    def get_discount(self):
        pass
    
    def display_info(self):
        pass

    def update_amt_spent(self,amount):
        self.totalamountspent += round(float(amount),2)

    def get_totalamountspent(self):
        return self.totalamountspent


class BasicCustomer(Customer):
    discountRate = 0.1
    def __init__(self, customerID, customerName, customerType='B', discountRate=None):
        super().__init__(customerID, customerName)
        self.customerType = customerType
        self.discountRate = discountRate if discountRate is not None else BasicCustomer.discountRate #[1]

    def get_customerType(self):
        return self.customerType
    
    def get_discountRate(self):
        return self.discountRate

    def get_discount(self, distanceFee):
        return distanceFee * BasicCustomer.discountRate
    
    def display_info(self):
        print("{:<15}{:<15}{:<15}{:<15}\n".format(self.customerID,self.customerName,self.customerType, self.discountRate))

    def set_discountRate(self, newDiscountRate):
        BasicCustomer.discountRate = newDiscountRate

class EnterpriseCustomer(Customer):

    def __init__(self, customerID, customerName, customerType = 'E', discountRate = 0.15, threshold = 100):
        super().__init__(customerID, customerName)
        self.customerType = customerType
        self.discountRate = discountRate
        self.threshold = threshold

    def get_customerType(self):
        return self.customerType
    
    def get_threshold(self):
        return self.threshold

    def get_discount(self, distanceFee):# For enterprise customer, if distanceFee is above threshold we add additional 5%(0.05) to the existing rate
        if distanceFee < float(self.threshold):
            return self.discountRate * distanceFee
        else:
            return (self.discountRate + 0.05) * distanceFee
        
    def get_discountRate(self):
        return self.discountRate
    
    def display_info(self):
        print("{:<15}{:<15}{:<15}{:<10}{:>7}\n".format(self.customerID,self.customerName, self.customerType, self.discountRate, self.threshold))
    
    def set_discountRate(self, newDiscountRate):
        self.discountRate = newDiscountRate

    def set_threshold(self, newThreshold):
        self.threshold = newThreshold

class Location:
    locationID = None
    locationName = ""

    def __init__(self, locationID, locationName):
        self.locationID = locationID
        self.locationName = locationName

    def set_locationName(self, locationName):
        self._locationName = locationName

    def get_locationName(self):
        return self.locationName
    
    def get_locationID(self):
        return self.locationID

    def display_info(self):
        print("{:<13}{:}".format(self.locationID, self.locationName))

class Rate:
    rateTypeID = None
    rateTypeName = ""
    ratePrice = 0

    def __init__(self, rateTypeID, rateTypeName, ratePrice):
        self.rateTypeID = rateTypeID
        self.rateTypeName = rateTypeName
        self.ratePrice = ratePrice

    def display_info(self):
        print("{:<13}{:<15}{:}".format(self.rateTypeID, self.rateTypeName, self.ratePrice))

    def get_price(self):
        return self.ratePrice
    
    def get_rateTypeName(self):
        return self.rateTypeName
    
    def set_price(self,ratePrice):
        self.ratePrice = ratePrice
    
    def get_rateID(self):
        return self.rateTypeID
    
class Service:
    serviceID = None
    serviceName = ""
    servicePrice = 0

    def __init__(self, serviceID, serviceName, servicePrice):
        self.serviceID = serviceID
        self.serviceName = serviceName
        self.servicePrice = servicePrice

    def display_info(self):
        print("{:<21}{:<25}{:}{:}".format(self.serviceID, self.serviceName, str(self.servicePrice), " (AUD)"))

    def set_serviceName(self, serviceName):
        self.serviceName = serviceName

    def get_serviceName(self):
        return self.serviceName

    def get_servicePrice(self):
        return self.servicePrice

class Package:
    packageID = None
    packageName = ""
    packageService = []
    
    def __init__(self, packageID, packageName, packageService):
        self.packageID = packageID
        self.packageName = packageName
        self.packageService = packageService

    def display_info(self):
        print("{:<21}{:<25}{:}".format(self.packageID, self.packageName, self.packageService))

    def get_packageService(self):
        return self.packageService
    
    def get_serviceName(self):
        return self.packageName

class Booking:
    ratePrice = 0.0
    distance = 0

    def __init__(self, current_trip = [], trip_distances = [], custName = None, departureLocation = None, destinationLocation = None, rateTypeName = "", serviceInput = None, basicFee  = 4.2, distanceFee = 0.0, discount = 0.0, totalCost = 0.0, distance = 0):
        self.custName = custName
        self.departureLocation = departureLocation
        self.destinationLocation = destinationLocation
        self.distance = distance # Used to store the total distance
        self.trip_distances = trip_distances
        self.rateTypeName = rateTypeName 
        self.service = serviceInput 
        self.basicFee = basicFee # This is for Basic fee calcualted via compute_cost
        self.distanceFee = distanceFee # This is for Distance fee calcualted via compute_cost
        self.discount = discount # This is for discount fee calcualted via compute_cost
        self.totalCost = totalCost
        self.current_trip = current_trip

    def get_custName(self):
        return self.custName
    
    def get_departureLocation(self):
        return self.departureLocation
    
    def get_trip_distances(self):
        return self.trip_distances
    
    def get_rateTypeName(self):
        return self.rateTypeName

    def get_serviceName(self):        
        return self.service
        
    def get_basicFee(self):        
        return self.basicFee

    def get_distanceFee(self):    
        return self.distanceFee

    def get_discount(self):    
        return self.discount
    
    def get_totalCost(self):
        return self.totalCost
    
    def get_current_trip(self):
        return self.current_trip 

    def add_current_trip(self,location): # Method used for adding the various locations to the existing booking
        self.current_trip.append(location)

    def display_info(self):
        print("{:},{:},{:},{:},{:},{:},{:},{:},{:},{:}".format(self.custName,self.departureLocation,self.current_trip[1:],self.trip_distances,self.rateTypeName,self.service,self.basicFee,self.distanceFee,self.discount,self.totalCost))

    def compute_cost(self,customer):# Method to compute cost that returns the distance fee, the basic fee, and the discount.

        distanceFee = round(self.distance * self.ratePrice, 2)

        if customer.get_customerType() == "B":
            return distanceFee, self.basicFee, round(customer.get_discount(distanceFee), 2)
        elif customer.get_customerType() == "E":
            return distanceFee, self.basicFee, round(customer.get_discount(distanceFee), 2)
        else:
            return distanceFee, self.basicFee, 0    

class Records:

    def __init__(self): # Initializing all the lists for the records objects
        self.existing_customers = []
        self.existing_locations = []
        self.existing_rates = []
        self.existing_services = []
        self.existing_packages = []
        self.existing_bookings = []

    def read_customers(self,customer_file):
        new_customer = []
        #Using try-except block to handle cases where there is no existing customers file
        try:
            file = open(customer_file,"r")
            line = file.readline()
            while line:
                fields_from_line = line.split(",")
                if fields_from_line[2].strip() == "B":
                    new_customer = BasicCustomer(fields_from_line[0].strip(),fields_from_line[1].strip(),fields_from_line[2].strip(),float(fields_from_line[3].strip()))
                elif fields_from_line[2].strip() == "E":
                    new_customer = EnterpriseCustomer(fields_from_line[0].strip(),fields_from_line[1].strip(),fields_from_line[2].strip(),float(fields_from_line[3].strip()),fields_from_line[4].strip())
                else:
                    print("Customer {} with Id {} has invalid customer type".format(fields_from_line[0],fields_from_line[1]))

                self.existing_customers.append(new_customer)
                line = file.readline()
            file.close()
        except FileNotFoundError:
            print("Customer file does not exist")
            exit()

    #fuction to find customer from the existing_customers list
    def find_customer(self,customerName):
        for i in range(len(self.existing_customers)):
            if(self.existing_customers[i].customerName).lower() == customerName.lower() or (self.existing_customers[i].customerID == customerName.lower()):
                return self.existing_customers[i]
        return None

    # Function to get the maximum ID of the customer form the existing_customer record
    def cust_maxID(self):
        for i in range(len(self.existing_customers)):
            if i == len(self.existing_customers) - 1:
                return self.existing_customers[i].get_id()

    #display the customer ID, name, customer type, the discount rate (first discount rate for Enterprise customers), and the threshold (for Enterprise customers)
    def list_customers(self):
            print("-" *69)
            print("{:<15}{:<15}{:<15}{:<10}{:>12}".format("CustomerID","CustomerName","CustomerType","DiscountRate","Threshold"))
            print("-" *69)
            for customer in self.existing_customers:
                customer.display_info()

    # Method used for writing into the customer file on exit of program
    def update_customersfile(self,customer_file):
        try:
            file = open(customer_file,"w")
            for customer in self.existing_customers:
                if customer.get_customerType() == 'B':
                    file.write(customer.get_id() + ", " + customer.get_name() + ", B, " + str(customer.get_discountRate()) + "\n")
                else:
                    file.write(customer.get_id() + ", " + customer.get_name() + ", E, " + str(customer.get_discountRate()) + ", " + str(customer.get_threshold()) + "\n")
            file.close()
        except FileNotFoundError:
            print("Location file does not exist")
            exit()

    # Function for reading from the locations file
    def read_locations(self,location_file):
        new_location = []
        #Using try-except block to handle cases where there is no existing location file
        try:
            file = open(location_file,"r")
            line = file.readline()
            while(line):
                fields_from_line = line.split(",")
                new_location = Location(fields_from_line[0].strip(),fields_from_line[1].strip())
                self.existing_locations.append(new_location)
                line = file.readline()
            file.close()
        except FileNotFoundError:
            print("Location file does not exist")
            exit()

    # Fuction to find location from the existing_customers list       
    def find_location(self,locationName):
        for i in range(len(self.existing_locations)):# Here locationName can be locationID or LocationName
            if(self.existing_locations[i].locationName).lower() == locationName.lower() or (self.existing_locations[i].locationID).lower() == locationName.lower():
                return self.existing_locations[i]
            else:
                if(len(self.existing_locations)-1) == i:
                    return None

    # Display the location ID and name
    def list_locations(self):
        print("-" *25)
        print("{:<13}{:}".format("LocationID","LocationName"))
        print("-" *25)
        for location in self.existing_locations:
            location.display_info()

    # Function to find the mamimum ID for the existing locations
    def location_maxID(self):
        for i in range(len(self.existing_locations)):
            if i == len(self.existing_locations) - 1:
                return self.existing_locations[i].get_locationID()

    # Below fuction is to allow adding new locations    
    def add_newlocation(self):
        newLocation = []
        # Creating list for accepting new locations
        newLocation = input("Please enter the new locations e.g. Geelong, Carlton, Southbank\n").split(",")
        for newloc in newLocation:
            #Checking if location already exists in the system. If yes, display exists and if not, add them
            if self.find_location(newloc.strip()) == None:
                newID = self.location_maxID()
                newID = "L" + str(int(newID[1:])+1)
                new_location = Location(newID,newloc.strip())
                self.existing_locations.append(new_location)
                print("Location " + newloc.strip() + " added to system")   
                
            else:
                print("Location " + newloc.strip() + " already exists")
        print("\n")

    # Below function is used for writing into the location file
    def update_locationsfile(self,location_file):
        try:
            file = open(location_file,"w")
            for location in self.existing_locations:
                file.write(location.get_locationID() + ", " + location.get_locationName() + "\n")
            file.close()
        except FileNotFoundError:
            print("Location file does not exist")
            exit()

    # Below method is used for reading the various bookings from the booking file
    def read_bookings(self,booking_file):

        #Using try-except block to handle cases where there is no existing location file
        try:
            file = open(booking_file,"r")
            line = file.readline()
            while(line):
                currentTrip = []
                trip_distances = []
                fields_from_line = line.split(",")
                customer = fields_from_line[0].strip()
                customerName = self.find_customer(customer).customerName
                departureLocation = fields_from_line[1].strip()
                departureLocationName = self.find_location(departureLocation).locationName
                currentTrip.append(departureLocationName)
                destinationLocations = fields_from_line[2:-6:2]
                for des in destinationLocations:
                    destinationLocation = self.find_location(des.strip()).locationName
                    currentTrip.append(destinationLocation)
                distances = fields_from_line[3:-6:2]
                for dis in distances:
                    distance = dis.strip()
                    trip_distances.append(float(distance))
                rate = fields_from_line[-6].strip()
                rateName = self.find_rate(rate).get_rateTypeName()
                service = fields_from_line[-5].strip()
                if service == "":
                    serviceName = ""
                else:
                    serviceName = self.find_service(service).get_serviceName()
                basicFee = fields_from_line[-4].strip()
                distanceFee = fields_from_line[-3].strip()
                discount = fields_from_line[-2].strip()
                totalCost = fields_from_line[-1].strip()
                new_booking = Booking(currentTrip, trip_distances, customerName, departureLocationName, destinationLocation, rateName, serviceName, basicFee, distanceFee, discount, totalCost)
                self.existing_bookings.append(new_booking)
                currentCustomer = self.find_customer(customer) # Trying to find the customer object
                currentCustomer.update_amt_spent(totalCost) # Using this method to update the customer amount spent
                line = file.readline()
            file.close()
        except FileNotFoundError:
            print("Booking file does not exist")
            exit()
        except:
            print("Cannot load the booking file")

    #display the booking information
    def list_bookings(self):
        for booking in self.existing_bookings:
            line = ""
            destinationList = booking.get_current_trip()[1:]
            distanceList = booking.get_trip_distances()
            for i in range(len(destinationList)):        
                writeLine =  destinationList[i] + ", " + str(distanceList[i])
                line = line + ", " + writeLine
            print(booking.get_custName() + ", " + booking.get_departureLocation() + line + ", " + booking.get_rateTypeName() + ", " + booking.get_serviceName() + ", " + str(booking.get_basicFee()) + ", " + str(booking.get_distanceFee()) + ", " + str(booking.get_discount()) + ", " + str(booking.get_totalCost()) + "\n")

    # Function to write into the booking file
    def update_bookingsfile(self,location_file):
        try:
            file = open(location_file,"w")
            for booking in self.existing_bookings:
                line = ""
                destinationList = booking.get_current_trip()[1:]
                distanceList = booking.get_trip_distances()
                for i in range(len(destinationList)):        
                    writeLine =  destinationList[i] + ", " + str(distanceList[i])
                    line = line + ", " + writeLine
                file.write(booking.get_custName() + ", " + booking.get_departureLocation() + line + ", " + booking.get_rateTypeName() + ", " + booking.get_serviceName() + ", " + str(booking.get_basicFee()) + ", " + str(booking.get_distanceFee()) + ", " + str(booking.get_discount()) + ", " + str(booking.get_totalCost()) + "\n")
            file.close()
        except FileNotFoundError:
            print("Booking file does not exist")
            exit()

    # Function to read from the rates file
    def read_rates(self,rate_file):
        new_rate = []
        #Using try-except block to handle cases where there is no existing location file
        try:
            file = open(rate_file,"r")
            line = file.readline()
            while(line):
                fields_from_line = line.split(",")
                new_rate = Rate(fields_from_line[0].strip(),fields_from_line[1].strip(),fields_from_line[2].strip())
                self.existing_rates.append(new_rate)
                line=file.readline()
            file.close()
        except FileNotFoundError:
            print("Rate file does not exist")
            exit()

    # Function to find rate from the existing_rates list
    def find_rate(self,rateTypeName):# Here rateTypeName can be rate type or rate ID
        for i in range(len(self.existing_rates)):
            if(self.existing_rates[i].rateTypeName).lower() == rateTypeName.lower() or (self.existing_rates[i].rateTypeID).lower() == rateTypeName.lower():
                return self.existing_rates[i]
        return None
    
    #display the rate type ID, name, and the price per km       
    def list_rates(self):
        print("-" *37)
        print("{:<13}{:<15}{:}".format("RateTypeID","RateTypeName","RatePrice"))
        print("-" *37)
        for rate in self.existing_rates:
            rate.display_info()
    
    
    def rate_maxID(self):
        for i in range(len(self.existing_rates)):
            if i == len(self.existing_rates) - 1:
                return self.existing_rates[i].get_rateID()
              
    # Below function used for evaluating the prices entered
    # Since prices are float, if a alphabet or special character detected, it throws an ValueError. Hence using try-except
    def validaterateprice(self,rateprice):
        for ratenum in range(len(rateprice)):
            try:
                if float(rateprice[ratenum].strip()) < 0:
                    print("Invalid entry! Rate prices should be more than 0")
                    return False
                elif float(rateprice[ratenum].strip()) == 0.0:
                    print("Invalid entry! Rare prices cannot be 0")
                    return False
            except ValueError:
                print("Invalid entry! Rate prices must be a number")
                return False
        return True
    
    def addupdate_rates(self, userinput):
        # Creating list to hold the rate type data entered
        ratetype = []
        rateprice = []

        try:
            ratetype = input("Please enter the rate types e.g. metropolitan, deluxe, premium\n").split(",")
            rateprice = input("Please enter the rate type prices in order of rate type entered e.g. 2.0, 2.5, 2.2\n").split(",")

            # Check if entered number of rate types matches with entered number of prices
            if len(ratetype) != len(rateprice):
                print("Invalid entry! Please make sure number of rate types and prices should match.\n")

            ratepricevalid = self.validaterateprice(rateprice)
            # If number of rate type and prices does not match, keep asking for correct data.
            # Created a specific function for validating the prices of rate type entered
            while not ratepricevalid:
                rateprice = input("Please enter the rate type prices in order of rate type entered e.g. 2.0, 2.5, 2.2\n").split(",")
                ratepricevalid = self.validaterateprice(rateprice)
                if len(ratetype) != len(rateprice):# Checking if the rate type and prices are missing
                    print("Invalid entry! Please make sure number of rate types and prices match.\n")
        except Exception as e:
            print(e)

        # Adding rate type
        if userinput == '1':
            # Adding value to the main list 'rates' after rounding off
            for i in range(len(ratetype)):
            #Checking if location already exists in the system. If yes, display exists and if not, add them
                if self.find_rate(ratetype[i].strip()) == None:
                    newRateID = self.rate_maxID()
                    newRateID = "R" + str(int(newRateID[1:])+1)
                    new_rate = Rate(newRateID,ratetype[i].strip(),round(float(rateprice[i].strip()),2))
                    self.existing_rates.append(new_rate)
                    print("Rate Type " + ratetype[i].strip() + " added to system")   
                else:
                    print("Rate " + ratetype[i].strip() + " already exists")

        # Updating rate type
        if userinput == '2':

            for i in range(len(ratetype)):
            #Checking if location already exists in the system. If yes, display exists and if not, add them
                if self.find_rate(ratetype[i].strip()) == None:# Validation if rate type exists in the system
                    print("Rate type " + ratetype[i].strip() + " does not exists")
                else:
                    currRate = self.find_rate(ratetype[i].strip())
                    currRate.set_price(round(float(rateprice[i].strip()),2))

    def update_ratesfile(self,rate_file):
        try:
            file = open(rate_file,"w")
            for rates in self.existing_rates:
                file.write(rates.get_rateID() + ", " + rates.get_rateTypeName() + ", " + rates.get_price() + "\n")
            file.close()
        except FileNotFoundError:
            print("Rate file does not exist")
            exit()

    def read_services(self,service_file):
        #Using try-except block to handle cases where there is no existing location file
        try:
            file = open(service_file,"r")
            line = file.readline()
            line = line.strip("\n")
            while(line):
                fields_from_line = line.split(",")
                if fields_from_line[0].startswith("S"):
                    new_service = Service(fields_from_line[0].strip(),fields_from_line[1].strip(),fields_from_line[2].strip())
                    self.existing_services.append(new_service)
                else:
                    new_package = Package(fields_from_line[0].strip(),fields_from_line[1].strip(),', '.join(fields_from_line[2:]).strip(" "))
                    self.existing_packages.append(new_package)
                line = file.readline()
                line = line.strip("\n")
            file.close()
        except FileNotFoundError:
            print("Services file does not exist")
            exit()
    
    def find_service(self, servicePackageInput):
        for i in range(len(self.existing_services)):
            if(self.existing_services[i].serviceName).lower() == servicePackageInput.lower() or (self.existing_services[i].serviceID).lower() == servicePackageInput.lower():
                return self.existing_services[i]
        for i in range(len(self.existing_packages)):
            if(self.existing_packages[i].packageName).lower() == servicePackageInput.lower() or (self.existing_packages[i].packageID).lower() == servicePackageInput.lower():
                return self.existing_packages[i]
        return None
       
    def find_servicePrice(self, servicePackageInput):# Here serviceName can be service name or service ID

        packagePrice = 0

        for i in range(len(self.existing_services)):
            if(self.existing_services[i].serviceName).lower() == servicePackageInput.lower() or (self.existing_services[i].serviceID).lower() == servicePackageInput.lower():
                return self.existing_services[i].get_servicePrice()
            
        for i in range(len(self.existing_packages)):
            if(self.existing_packages[i].packageName).lower() == servicePackageInput.lower() or (self.existing_packages[i].packageID).lower() == servicePackageInput.lower():
                services = self.existing_packages[i].get_packageService().split(",")
                for j in range(len(services)):
                    for k in range(len(self.existing_services)):
                        if self.existing_services[k].serviceID.strip() == services[j].strip():
                            servicePrice = self.existing_services[j].get_servicePrice()
                            packagePrice = packagePrice + float(servicePrice)
                packagePrice = 0.8 * packagePrice # Price of a package is 80% of the original services
                return packagePrice
        return None

    def list_services(self):
        print("-" *68)
        print("{:<21}{:<25}{:}".format("ServiceID/PackageID","ServiceName/PackageName","ServicePrice/Services"))
        print("-" *68)
        for service in self.existing_services:
            service.display_info()
        for package in self.existing_packages:
            package.display_info()

    def displaymostvaluablecustomer(self):
        try:
            max_person = max(self.existing_customers, key=lambda x: x.totalamountspent)

            print("Most valuable customer/s")
            print(f"{'Customer Name' : <15}{'Money Spent' : ^25}")

            print(f"{max_person.get_name() : <15}{max_person.get_totalamountspent() : ^25}")
        except:
            print("Invalid option! No Bookings made yet")

    def displaypastbooking(self):
        cust_name = input("Enter the name of the existing customer:\n").strip()
        # Fetch booking history for the customer entered by the user

        isValidCustomer = False
        while not isValidCustomer:
            if self.find_customer(cust_name) == None:
                print("No booking history found for this customer.")
                cust_name = input("Please enter name of the existing customer.\n").strip()
            else:
                print("This is the booking history of " + cust_name)
                i = 1
                for booking in self.existing_bookings:
                    if booking.custName.lower() == cust_name.lower():
                        print("Booking " + str(i))
                        print("Departure ", booking.departureLocation)
                        print("Destination ",booking.current_trip[1:])
                        if booking.service != "":
                            print("Service ",booking.service)
                        print("Total Cost ", booking.totalCost)
                        i += 1
                isValidCustomer = True


class Operations():

    # Limiting the page width to 50 characters in order to format the receipt and menu properly
    pagewidth = 70
    # Creating below variable for running the taxi system continuously. If false, program is terminated
    isProgramExecute = True
    # Dictionary was used to display and store menu. I hope to access the menu using the keys in dictionary[1]
    menu = {
                1: 'Book a trip',
                2: 'Add/update rate types and prices',
                3: 'Display existing customers',
                4: 'Display existing locations',
                5: 'Display existing rate types',
                6: 'Display existing services/packages',
                7: 'Display all bookings',
                8: 'Display the most popular customer',
                9: 'Display a customer booking history',
                10: 'Add new locations',
                11: 'Adjust the discount rate of all Basic customers',
                12: 'Adjust the discount rate of an Enterprise customer',
                0: 'Exit the program'
            }

    def printmenu(self):
        print("\n")
        print('#' * Operations.pagewidth)
        print("You can choose from the following options:")
        key = list(Operations.menu) 
        i = 0
        while i < len(key):
            print(key[i],":",Operations.menu[key[i]])
            i += 1
        print('#' * Operations.pagewidth)
        print("\n")

    def execute(self):

        fileNames = ['customers.txt','locations.txt','rates.txt','services.txt','bookings.txt']

        # Get file names from command line arguments or use defaults
        if len(sys.argv) >= 2:
            customer_file = sys.argv[1]
        else:
            customer_file = fileNames[0]
        if len(sys.argv) >= 3:
            location_file = sys.argv[2]
        else:
            location_file = fileNames[1]
        if len(sys.argv) >= 4:
            rate_file = sys.argv[3]
        else:
            rate_file = fileNames[2]
        if len(sys.argv) >= 5:
            service_file = sys.argv[4]
        else:
            service_file = fileNames[3]
        if len(sys.argv) >= 6:
            booking_file = sys.argv[5]
        else:
            booking_file = fileNames[4]

        if len(sys.argv) > 1:
            if len(sys.argv) < 5 or len(sys.argv) > 6:
                print("Error: Wrong number of arguments.")
                print("Please enter: python your_program.py customer_file.txt location_file.txt rate_file.txt service_file.txt [booking_file.txt]")
                exit()

        record = Records()
        record.read_customers(customer_file)
        record.read_locations(location_file)
        record.read_rates(rate_file)
        record.read_services(service_file)
        record.read_bookings(booking_file)

        print("\n")
        print("Welcome to the RMIT taxi management system!")
        self.printmenu()
        isProgramExecute = True

        while isProgramExecute:
            option = input("Choose one option: ").strip()
            if int(option) == 1:
                # Calling the Taxi booking function
                new_booking = Booking()

                self.bookingtaxi(record, new_booking)
                self.printmenu()
            elif int(option) == 2:

                userinput = input("1 : Add rate type\n2 : Update rate type\n")
                isValidOption = False
                # Asking input from user if he wants to add or update rate type.
                # Since answer is just 1 or 2, accepting as string rather than converting to number and validating
                while not isValidOption:
                    if userinput not in ['1', '2']:
                        userinput = input("Invalid option. Please choose '1' or '2'.\n")
                    else:
                        isValidOption = True
                        record.addupdate_rates(userinput)
                self.printmenu()
            elif int(option) == 3:
                record.list_customers()
                self.printmenu()
            elif int(option) == 4:
                record.list_locations()
                self.printmenu()
            elif int(option) == 5:
                record.list_rates()
                self.printmenu()
            elif int(option) == 6:
                record.list_services()
                self.printmenu()
            elif int(option) == 7:
                record.list_bookings()
                self.printmenu()
            elif int(option) == 8:
                record.displaymostvaluablecustomer()
                self.printmenu()
            elif int(option) == 9:
                record.displaypastbooking()
                self.printmenu()
            elif int(option) == 10:
                record.add_newlocation()
                self.printmenu()
            elif int(option) == 11:
                isValidBDiscountRate = False
                newDiscountRate = input("Enter the new discount rate for all the Basic Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                while not isValidBDiscountRate:
                    try:
                        if float(newDiscountRate) < 0:
                            print("Invalid entry! Discount rate should be more than 0")
                            newDiscountRate = input("Enter the new discount rate for all the Basic Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                        elif float(newDiscountRate) == 0.0:# Since trip distance is float, using 0.0 as it was giving error if entered as just '0'
                            print("Invalid entry! Discount rate cannot be 0")
                            newDiscountRate = input("Enter the new discount rate for all the Basic Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                        elif float(newDiscountRate) > 1.0:# Since trip distance is float, using 0.0 as it was giving error if entered as just '0'
                            print("Invalid entry! Discount rate cannot more than 0")
                            newDiscountRate = input("Enter the new discount rate for all the Basic Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                        else:
                            isValidBDiscountRate = True
                            BasicCustomer.set_discountRate(self, float(newDiscountRate))
                    except ValueError:
                        print("Invalid entry! Discount rate must be a number")
                        newDiscountRate = input("Enter the new discount rate for all the Basic Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                self.printmenu()
            elif int(option) == 12:
                enterpriseCustInput = input("Enter ID or name of the enterprise customer you wish to change\n").strip()

                isValidEnterpriseCustomer = False
                while not isValidEnterpriseCustomer:
                    if record.find_customer(enterpriseCustInput) == None:
                        enterpriseCustInput = input("Enter ID or name of the enterprise customer you wish to change\n").strip()
                    else:
                        enterpriseCustomer = record.find_customer(enterpriseCustInput)
                        if enterpriseCustomer.get_customerType() == 'E':
                            isValidEnterpriseCustomer = True
                        else:
                            print("Entered customer is not Enterprise Type\n")
                            enterpriseCustInput = input("Enter ID or name of the enterprise customer you wish to change\n").strip()
                print("\n")
                
                isValidEDiscountRate = False
                newFirstDiscountRate = input("Enter the new discount rate for " + enterpriseCustomer.get_name() + " [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                
                while not isValidEDiscountRate:
                    try:
                        if float(newFirstDiscountRate) < 0:
                            print("Invalid entry! Discount rate should be more than 0")
                            newFirstDiscountRate = input("Enter the new discount rate for all the Enterprise Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                        elif float(newFirstDiscountRate) == 0.0:# Since trip distance is float, using 0.0 as it was giving error if entered as just '0'
                            print("Invalid entry! Discount rate cannot be 0")
                            newFirstDiscountRate = input("Enter the new discount rate for all the Enterprise Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                        elif float(newFirstDiscountRate) > 1.0:# Since trip distance is float, using 0.0 as it was giving error if entered as just '0'
                            print("Invalid entry! Discount rate cannot more than 0")
                            newFirstDiscountRate = input("Enter the new discount rate for all the Enterprise Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                        else:
                            isValidEDiscountRate = True
                            enterpriseCustomer.set_discountRate(float(newFirstDiscountRate))
                    except ValueError:
                        print("Invalid entry! Discount rate must be a number")
                        newFirstDiscountRate = input("Enter the new discount rate for all the Basic Customer [enter a value between 0-1 only, e.g. 0.7, 0.8]:\n").strip()
                self.printmenu()
            
            elif int(option) == 0:
                record.update_locationsfile(location_file)
                record.update_ratesfile(rate_file)
                record.update_customersfile(customer_file)
                record.update_bookingsfile(booking_file)
                isProgramExecute = False

    def bookingtaxi(self, record, new_booking):

        new_booking.current_trip = []
        new_booking.trip_distances = []

        # Get user input for customer name. Check if it contains all alphabets otherwise display warning and 
        # Ask for valid customer name till a correct one entered
        isValidCustomer = False
        custName = input("Enter the name of the customer [e.g. Kaustubh]:\n").strip()
        while not isValidCustomer:
            if record.find_customer(custName) == None:
                if custName.isalpha():
                    isValidCustomer = True
                else:
                    custName = input("Incorrect name! Please enter a valid name of the customer [e.g. Kaustubh]:\n").strip()
            else:
                custName = record.find_customer(custName).get_name()
                isValidCustomer = True
        print("\n")

        new_booking.custName = custName

        # Get user input for departure location. 
        # Using while loop to check if entered location is from the list of location provided and reenter if not
        departureLocation = input("Enter the depature location [enter a valid location only, e.g. Melbourne]:\n").strip()
        while record.find_location(departureLocation) == None:
            departureLocation = input("Incorrect departure location! Please enter a valid location only, e.g. Melbourne:\n").strip()
        print("\n")

        new_booking.departureLocation = record.find_location(departureLocation).locationName
        new_booking.add_current_trip(new_booking.departureLocation)

        isContinueBooking = False
        isValidDestination = False

        while not isContinueBooking:  

            destinationLocation = input("Enter the destination location [enter a valid location only, e.g. Fitzroy]:\n").strip()
            while not isValidDestination:
                if record.find_location(destinationLocation) == None:
                    destinationLocation = input("Please enter a valid destination, e.g. Fitzroy:\n").strip()
                elif record.find_location(destinationLocation).locationName == new_booking.current_trip[-1]:#Checking if the entered destination is the same as departure location
                    print("Incorrect entry! Entered address is same as departure")
                    destinationLocation = input("Please enter a valid destination, e.g. Fitzroy:\n").strip()
                else:
                    isValidDestination = True
            print("\n")

            new_booking.destinationLocation = record.find_location(destinationLocation).locationName

            # To track the various bookings as well as validation of the destination, I am making an list of the trip locations  
            new_booking.add_current_trip(new_booking.destinationLocation)

            isValidDistance = False
            # Get user input for trip distance and rounding it off to 2 decimal places https://sparkbyexamples.com/python/python-limit-floats-to-two-decimal-points/ 
            new_booking.distance = input("Enter the distance (km) [enter a positive number only, e.g. 6.7, 3.8]:\n").strip()
            # Below code is for validating the number trip distance entered. Using try-except to keep running the loop till
            # Valid input is recieved.
            while not isValidDistance:
                try:
                    if float(new_booking.distance) < 0:
                        print("Invalid entry! Distance should be more than 0")
                        new_booking.distance = input("Enter the distance (km) [enter a positive number only, e.g. 6.7, 3.8]:\n").strip()
                        isValidDistance = False
                    elif float(new_booking.distance) == 0.0:# Since trip distance is float, using 0.0 as it was giving error if entered as just '0'
                        print("Invalid entry! Distance cannot be 0")
                        new_booking.distance = input("Enter the distance (km) [enter a positive number only, e.g. 6.7, 3.8]:\n").strip()
                        isValidDistance = False
                    else:
                        isValidDistance = True
                except ValueError:
                    print("Invalid entry! Distance must be a number")
                    new_booking.distance = input("Enter the distance (km) [enter a positive number only, e.g. 6.7, 3.8]:\n").strip()
                    isValidDistance = False
                    
            new_booking.distance = round(float(new_booking.distance), 2)# Rounding off to 2 decimal places
            print("\n")

            # To store all the trip distances, appending all in a list
            new_booking.trip_distances.append(new_booking.distance)

            # Below code is for asking if customer want to continue booking. Since we are only accepting y and n
            # Using if-elif-else loop within while loop for getting correct option
            validOption = False
            continueBooking = input("Do you wish to make another booking? Please enter 'y' for yes and 'n' for no\n").strip()
            while not validOption:
                if continueBooking.upper() == 'Y':
                    isContinueBooking = False
                    isValidDestination = False
                    validOption = True
                elif continueBooking.upper() == 'N':
                    isContinueBooking = True
                    isValidDestination = True
                    validOption = True
                else:
                    continueBooking = input("Invalid entry! Please enter 'y' for yes and 'n' for no\n").strip()
            print("\n")
            
        new_booking.rateTypeName = input("Enter the rate type [enter a valid type only, e.g. standard, peak, weekends, holiday]:\n").strip()
        while record.find_rate(new_booking.rateTypeName) == None:
            print("Invalid rate type!")
            new_booking.rateTypeName = input("Enter the rate type [enter a valid type only, e.g. standard, peak, weekends, holiday]:\n").strip()
            print("\n")

        new_booking.rateTypeName = record.find_rate(new_booking.rateTypeName).rateTypeName
        
        new_booking.ratePrice = float(record.find_rate(new_booking.rateTypeName).ratePrice)

        new_booking.distance = round(sum(new_booking.trip_distances),2)# Adding all distances into single variable trip distance

        if record.find_customer(new_booking.custName) == None:
            customerType = input("Customer does not exist!\nPlease write \"B\" for basic and \"E\" for Enterprise\n")
            if customerType.upper() == "E":
                customer = EnterpriseCustomer(int(record.cust_maxID())+1,new_booking.custName,customerType)
            elif customerType.upper() == "B":
                customer = BasicCustomer(int(record.cust_maxID())+1,new_booking.custName,customerType)
            else:
                print("Invalid entry!")
                customerType = input("Customer does not exist!\nPlease write \"B\" for basic and \"E\" for Enterprise\n")
        else:
            print("Customer found of type {:}".format(record.find_customer(new_booking.custName).get_customerType()))
            customer = record.find_customer(new_booking.custName)

        # Below code is for asking if customer wants to add a service or package. Since we are only accepting y and n
        # Using if-elif-else loop within while loop for getting correct option
        validOption = False
        addPackage = input("Do you wish to order extra service/package? y/n\n").strip()
        while not validOption:
            if addPackage.upper() == 'Y':
                validOption = True
                record.list_services()
                serviceName = input("Which service/package do you wish to order?\n").strip()
                while record.find_service(serviceName) == None:
                    print("Invalid entry!\n")
                    serviceName = input("Which service/package do you wish to order?\n").strip()
                serviceFee = round(float(record.find_servicePrice(serviceName)),2)
                serviceName = record.find_service(serviceName).get_serviceName()
                new_booking.service = serviceName
            elif addPackage.upper() == 'N':
                validOption = True
                serviceFee = 0
                new_booking.service = ""
            else:
                addPackage = input("Invalid entry! Please enter 'y' for yes and 'n' for no\n").strip()
        print("\n")

        distanceFee,basicFee,discountFee = new_booking.compute_cost(customer)
        totalCost = distanceFee + basicFee - discountFee + serviceFee
        totalCost = round(totalCost, 2)# Rounding off to 2 decimal place

        new_booking.basicFee = basicFee
        new_booking.distanceFee = distanceFee
        new_booking.discount = discountFee
        new_booking.totalCost = totalCost

        customer.update_amt_spent(new_booking.totalCost)
        record.existing_bookings.append(new_booking)
        record.existing_customers.append(customer)

        # Printing the tax receipt block
        # Limiting the receipt width to 50 characters
        print("-" * Operations.pagewidth)
        print(" " * 19 + "Taxi Receipt" + " " * 19)
        # Total receipt page is 50 character. "Taxi Receipt" takes 12
        # Hence, 50-12=38/2=19 for both sides padding
        print("-" * Operations.pagewidth)
        print("Name:" + " " * 20 + new_booking.custName)
        print("Departure:" + " " * 15 + new_booking.departureLocation)
        for booking_num in range(len(new_booking.trip_distances)):
            print("Destination:" + " " * 13 + new_booking.current_trip[booking_num+1])
            print("Distance:" + " " * 16 + str(new_booking.trip_distances[booking_num]))
        print("Rate:" + " " * 20 + str(new_booking.ratePrice) + " (AUD per km)")
        print("Total Distance:" + " " * 10 + str(new_booking.distance) + " (km)")
        print("Service Added:" + " " * 11 + str(new_booking.service))
        print("-" * Operations.pagewidth)


        print("Basic fee:" + " " * 15 + str(new_booking.basicFee) + " (AUD)")
        print("Distance fee:" + " " * 12 + str(new_booking.distanceFee) + " (AUD)")
        print("Discount fee:" + " " * 12 + str(new_booking.discount) + " (AUD)")
        print("Service fee:" + " " * 13 + str(serviceFee) + " (AUD)")
        print("-" * Operations.pagewidth)
        print("Total cost:" + " " * 14 + str(new_booking.totalCost) + " (AUD)")
                

operation = Operations()
operation.execute()

    
#Reference
# [1]Duncan, “How should I declare default values for instance variables in Python?,” Stack Overflow, Apr. 21, 2021. 
# https://stackoverflow.com/questions/2681243/how-should-i-declare-default-values-for-instance-variables-in-python (accessed Oct. 14, 2023).
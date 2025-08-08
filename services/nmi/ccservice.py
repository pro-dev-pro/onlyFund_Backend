from io import StringIO
import io
import urllib.parse
import pycurl
import urllib
import urllib.parse as urlparse
from urllib.parse import parse_qs

class Ccservice:

    
    def __init__(self):
        self.login = dict()
        self.order = dict()
        self.billing = dict()
        self.shipping = dict()
        self.responses = dict()

    def setLogin(self, security_key):
        self.login["security_key"] = security_key

    def setOrder(self, orderid, orderdescription, shipping, ipadress, tax, ponumber):
        self.order["orderid"] = orderid
        self.order["orderdescription"] = orderdescription
        self.order["shipping"] = shipping
        self.order["ipaddress"] = ipadress
        self.order["tax"] = "{0:.2f}".format(float(tax))
        self.order["ponumber"] = ponumber

    def setBilling(
        self,
        firstname,
        lastname,
        company,
        address1,
        address2,
        city,
        state,
        zip,
        country,
        phone,
        fax,
        email,
        website,
    ):

        self.billing["firstname"] = firstname
        self.billing["lastname"] = lastname
        self.billing["company"] = company
        self.billing["address1"] = address1
        self.billing["address2"] = address2
        self.billing["city"] = city
        self.billing["state"] = state
        self.billing["zip"] = zip
        self.billing["country"] = country
        self.billing["phone"] = phone
        self.billing["fax"] = fax
        self.billing["email"] = email
        self.billing["website"] = website

    def setShipping(
        self,
        firstname,
        lastname,
        company,
        address1,
        address2,
        city,
        state,
        zipcode,
        country,
        email,
    ):
        self.shipping["firstname"] = firstname
        self.shipping["lastname"] = lastname
        self.shipping["company"] = company
        self.shipping["address1"] = address1
        self.shipping["address2"] = address2
        self.shipping["city"] = city
        self.shipping["state"] = state
        self.shipping["zip"] = zipcode
        self.shipping["country"] = country
        self.shipping["email"] = email

    def doSale(self, amount, ccnumber, ccexp, cvv=""):

        query = ""
        # Login Information

        query = (
            query
            + "security_key="
            + urllib.parse.quote_plus(self.login["security_key"])
            + "&"
        )
        # Sales Information
        query += "ccnumber=" + urllib.parse.quote_plus(ccnumber) + "&"
        query += "ccexp=" + urllib.parse.quote_plus(ccexp) + "&"
        query += (
            "amount=" + urllib.parse.quote_plus("{0:.2f}".format(float(amount))) + "&"
        )
        if cvv != "":
            query += "cvv=" + urllib.parse.quote_plus(cvv) + "&"
        # Order Information
        query += "&".join(
            f"{key}={urllib.parse.quote_plus(str(value))}"
            for key, value in self.order.items()
        )
        # Billing Information
        query += "&".join(
            f"{key}={urllib.parse.quote_plus(str(value))}"
            for key, value in self.billing.items()
        )
        # Shipping Information
        query += "&".join(
            f"{key}={urllib.parse.quote_plus(str(value))}"
            for key, value in self.shipping.items()
        )
        """ # Shipping Information
        for key,value in self.shipping.iteritems():
            query += key +"=" + urllib.quote(str(value)) + "&" """

        query += "type=sale"
        return self.doPost(query)

    def doPost(self, query):

        response_buffer = io.BytesIO()

        curlObj = pycurl.Curl()
        curlObj.setopt(pycurl.POST, 1)
        curlObj.setopt(pycurl.CONNECTTIMEOUT, 30)
        curlObj.setopt(pycurl.TIMEOUT, 30)
        curlObj.setopt(pycurl.HEADER, 0)
        curlObj.setopt(pycurl.SSL_VERIFYPEER, 0)
        curlObj.setopt(pycurl.WRITEFUNCTION, response_buffer.write)

        curlObj.setopt(pycurl.URL, "https://secure.nmi.com/api/transact.php")
        curlObj.setopt(pycurl.POSTFIELDS, query.encode())

        curlObj.perform()

        data = response_buffer.getvalue().decode()  # Decode response for parsing
        response_dict = parse_qs(data)

        # Update self.responses dictionary
        for key, value in response_dict.items():
            self.responses[key] = value[0]

        return self.responses

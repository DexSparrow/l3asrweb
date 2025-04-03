#! /usr/bin/bash
echo "Installing requirements"
pip install -r requirements.txt
echo "Done installing requirements"
echo "Creating your server identification(name)"
echo -n "Enter name for your server:"
read nameserver
echo "servername=$nameserver" > .myname
echo "Server identification done!"
which python
if [ $? -eq 0 ];then
    python manage.py runserver 0.0.0.0:8005
else
    python3 manage.py runserver 0.0.0.0:8005
fi
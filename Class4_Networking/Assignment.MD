
# I chose MD as it just looks nicer :)

Website for hosting can be found at mohammedtdev.site or www.mohammedtdev.site :)

So, this file will document the assignment task on how I ran a EC2 instance on AWS and enabled Ngginx.

# Pre requisites:

Buy a domain - I bought a testing domain - mohammedtdev.site.
After acquiring this domain I added a A record to point to where IPv4 addresses should
be pointed to:)

# Server instance:

I enabled an Amazon AWS EC2 instance on the AWS console. After enabling the instance,
Which was using an Ubuntu Distro purely from preference, I then connected remote to
this instance using SSH from my machine in WSL. All good :)

Side note - SSH via WSL was done by following the Steps in EC2 which requires a downloaded
.pem file. This enables the SSH connection to happen.

Now, After connecting to the instance using SSH, we then install nginx.
Nginx acts as a middleman and can serve web requests to people attempting to connect to it
in this case, Port 80 of our EC2 instance. With Nginx listening on HTTP port 80, it can serve
HTTP requests.

# Generate an HTTPS SSL/TLS certificate for nginx

sudo apt update - Updates the package lists

sudo apt install certbot python3-certbot-nginx -y - Installs Certbot and the Nginx plugin

certbot --version - Checks the installed Certbot version

sudo certbot --nginx -d yourdomain.com - Requests a certificate and configures Nginx

sudo certbot certificates - Displays certificates currently installed

sudo certbot renew --dry-run - Tests whether automatic renewal works

sudo certbot renew - Attempts to renew certificates that are due

# Note: You need a working domain name pointing to your EC2 instance before requesting a certificate.


# The commands used to install and make sure nginx was running smooth can be found below.

Nginx commands section:

sudo apt install nginx - Installs Nginx

sudo systemctl start nginx - Starts Nginx

sudo systemctl status nginx - Checks whether Nginx is running

sudo systemctl restart nginx - Restarts Nginx

sudo systemctl enable nginx - Starts Nginx automatically on boot

curl -I http://localhost - Tests the local HTTP response

# Adding custom html page instead of default nginx man page

After making sure everything is running smooth, I added my own hello world index.html file.

To do this, go into - var/www/html. This is where the instance will look for the html file in the
instance directory.

Add in a index.html file and paste in your html code using nano or vim.

Make sure that in the config file for nginx - sudo nano /etc/nginx/sites-available/default 
that index.html is listed on there. 

Then reload nginx - sudo systemctl reload nginx

Then it will be working :)

# Adding in custom get requests for html requests e.g. /test

Okay so in the /var/www/html, add in a directory. Lets say its test...

Within the test directory you can add in the files needed.

Then within the nginx sites available config file, sudo nano /etc/nginx/sites-available/default 
Add in your own location under the server block. This will tell the nginx server where they can
find the files for the specific get request. example:
location /test {
    root /var/www/html;
    index index.html;
}


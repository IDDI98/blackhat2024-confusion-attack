#!/usr/bin/perl
use strict;
use warnings;

my $secret_data = "SECRET_DOWNLOAD_TOKEN_12345";

print "Content-Type: text/html\n\n";
print "<html><body>";
print "<h1>Download Started</h1>";
print "<p>Your token is valid. Preparing download...</p>";
print "</body></html>";

exit 0;

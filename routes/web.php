<?php

// Shipyard fixture: Laravel. The contract (shipyard e2e/framework_matrix.py):
// greeting.txt is what /greeting serves; "CRASH..." fails the start
// (AppServiceProvider); "ERROR500..." makes / answer 500, as a broken
// commit would.

use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Route;

function shipyard_greeting(): string
{
    return trim(file_get_contents(base_path('greeting.txt')));
}

Route::get('/', function () {
    if (str_starts_with(shipyard_greeting(), 'ERROR500')) {
        throw new RuntimeException('greeting.txt starts with ERROR500');
    }

    return 'Laravel on Shipyard: '.shipyard_greeting();
});

Route::get('/greeting', fn () => response(shipyard_greeting(), 200, ['Content-Type' => 'text/plain']));

Route::get('/db', fn () => ['ok' => true, 'version' => DB::selectOne('select version() as v')->v]);

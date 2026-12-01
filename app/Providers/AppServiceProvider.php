<?php

namespace App\Providers;

use Illuminate\Support\ServiceProvider;

class AppServiceProvider extends ServiceProvider
{
    /**
     * Register any application services.
     */
    public function register(): void
    {
        //
    }

    /**
     * Bootstrap any application services.
     */
    public function boot(): void
    {
        // The fixture's "CRASH": Railpack runs `php artisan migrate --force`
        // before the server on every start (and other artisan commands while
        // building), so failing in `migrate` fails the start, not the build,
        // as a broken migration would. Requests are not affected.
        $migrating = $this->app->runningInConsole() && in_array('migrate', $_SERVER['argv'] ?? [], true);
        if ($migrating && str_starts_with(trim(file_get_contents(base_path('greeting.txt'))), 'CRASH')) {
            throw new \RuntimeException('greeting.txt starts with CRASH: failing on start');
        }
    }
}

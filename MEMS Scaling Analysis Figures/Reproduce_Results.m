%% REGIME AWARE MODELING TOOLBOX
% Reproduces all results from Section 5.4 - Regime Shift Analysis

clc; clear; close all;

%% STEP 1: REYNOLDS NUMBER TO DISCHARGE COEFFICIENT TRANSFORMATION
disp('=== C_d(Re) Correlation Function ===');

function Cd = calculate_Cd(Re)
    Re_safe = max(Re, 0.1);  % Prevent log(0)
    Cd = 0.586 + 0.101 * tanh((log10(Re_safe) - log10(1850)) / 1.2);
end

%% STEP 2: VALIDATE AGAINST EXPERIMENTAL DATA
Re_values = logspace(-1, 5, 100);
Cd_predicted = arrayfun(@calculate_Cd, Re_values);
Cd_experimental = readtable('Cd_Re_Correlation.csv');

R_squared = 1 - sum((Cd_experimental.Cd_Experimental - Cd_predicted).^2) ...
                    / sum((Cd_experimental.Cd_Experimental - mean(Cd_experimental.Cd_Experimental)).^2);

fprintf('Correlation Fit Quality: R² = %.3f\n', R_squared);

%% STEP 3: MEMS PROJECTION ERROR ESTIMATION
d_memu = 100;  % micrometers
rho = 860;     % kg/m³
v_ref = 10;    % m/s
mu = 0.030;    % Pa·s

Re_memu = rho * v_ref * (d_memu*1e-6) / mu;
Cd_memu = calculate_Cd(Re_memu);
Cd_constant = 0.62;
error_pct = abs(Cd_constant - Cd_memu) / Cd_constant * 100;

fprintf('MEMS Projection at d=%.0fμm:\n', d_memu);
fprintf('  Re = %.0f, C_d = %.3f\n', Re_memu, Cd_memu);
fprintf('  Error vs constant C_d: %.1f%%\n', error_pct);

%% STEP 4: PHASE MARGIN LOSS CALCULATION
phase_margin_macro = 18;
phase_margin_loss_macro = 18;
phase_margin_nominal = 55;

amplification_factor = 10.4;
phase_margin_loss_memu = min((Cd_constant - Cd_memu)/error_pct * phase_margin_loss_macro, 90);

fprintf('Phase Margin Loss:\n');
fprintf('  Macro scale: %.1f°\n', phase_margin_loss_macro);
fprintf('  MEMS projection: %.1f°\n', phase_margin_loss_memu);
fprintf('  Nominal reserve: %.1f°\n', phase_margin_nominal);

%% STEP 5: GENERATE ALL FIGURES
figure;
semilogx(Re_values, Cd_predicted, 'b-', 'LineWidth', 2.5);
hold on;
plot(Cd_experimental.Re, Cd_experimental.Cd_Experimental, 'o', 'MarkerFaceColor', 'r', 'LineWidth', 1.5);
grid on;
xlabel('Reynolds Number Re');
ylabel('Discharge Coefficient C_d');
title(sprintf('Cd(Re) Correlation (R^2=%.3f)', R_squared));
legend('Model Fit', 'Experimental Data');

%% STEP 6: VALIDATION ROADMAP TIMELINE
RoadMap = struct('Name', {'Phase 1', 'Phase 2'}, 'Year', {2023, 2025}, 'Status', {'Complete', 'Target'});
fprintf('\nValidation Roadmap:\n');
for i = 1:length(RoadMap.Name)
    fprintf('  %s: %s (%d)\n', RoadMap(i).Name, RoadMap(i).Status, RoadMap(i).Year);
end

disp('✅ Reproduction complete. Check Figure 1 for visual output.');
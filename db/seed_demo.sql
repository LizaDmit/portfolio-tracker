--
-- PostgreSQL database dump
--

\restrict vPDCycRtBaaagiZA4xHDSmL8RzxLIoWsJ0LHHPToifUCJw1r4j6UoqTCeMCBGpG

-- Dumped from database version 18.7 (Debian 18.7-1.pgdg13+5)
-- Dumped by pg_dump version 18.7 (Debian 18.7-1.pgdg13+5)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: fx_rates; Type: TABLE DATA; Schema: public; Owner: portfolio
--

INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (10, '2026-12-07', 'EUR', 'HKD', 8.511600);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (9, '2026-12-07', 'EUR', 'USD', 1.086500);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (12, '2026-12-08', 'EUR', 'HKD', 8.493900);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (11, '2026-12-08', 'EUR', 'USD', 1.084600);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (14, '2026-12-09', 'EUR', 'HKD', 8.516400);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (13, '2026-12-09', 'EUR', 'USD', 1.088000);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (16, '2026-12-10', 'EUR', 'HKD', 8.500700);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (15, '2026-12-10', 'EUR', 'USD', 1.085500);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (18, '2026-12-11', 'EUR', 'HKD', 8.475100);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (17, '2026-12-11', 'EUR', 'USD', 1.082000);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (2, '2026-12-01', 'EUR', 'HKD', 8.548600);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (1, '2026-12-01', 'EUR', 'USD', 1.090700);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (4, '2026-12-02', 'EUR', 'HKD', 8.507200);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (3, '2026-12-02', 'EUR', 'USD', 1.085600);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (6, '2026-12-03', 'EUR', 'HKD', 8.480700);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (5, '2026-12-03', 'EUR', 'USD', 1.082700);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (8, '2026-12-04', 'EUR', 'HKD', 8.461300);
INSERT INTO public.fx_rates (id, rate_date, base_currency, quote_currency, rate) VALUES (7, '2026-12-04', 'EUR', 'USD', 1.080100);


--
-- Data for Name: instruments; Type: TABLE DATA; Schema: public; Owner: portfolio
--

INSERT INTO public.instruments (id, symbol, name_i, currency, asset_type) VALUES (1, 'AAPL', 'Apple Inc.', 'USD', 'stock');
INSERT INTO public.instruments (id, symbol, name_i, currency, asset_type) VALUES (2, '0700.HK', 'Tencent Holdings', 'HKD', 'stock');
INSERT INTO public.instruments (id, symbol, name_i, currency, asset_type) VALUES (3, 'SAP.DE', 'SAP SE', 'EUR', 'stock');
INSERT INTO public.instruments (id, symbol, name_i, currency, asset_type) VALUES (4, 'SPY', 'SPDR S&P 500 ETF', 'USD', 'etf');


--
-- Data for Name: prices; Type: TABLE DATA; Schema: public; Owner: portfolio
--

INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (12, 2, '2026-12-03', 341.799988, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (13, 2, '2026-12-04', 334.399994, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (19, 3, '2026-12-01', 189.779999, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (20, 3, '2026-12-02', 189.080002, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (21, 3, '2026-12-03', 186.020004, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (22, 3, '2026-12-04', 191.059998, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (27, 4, '2026-12-01', 739.049988, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (28, 4, '2026-12-02', 738.859985, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (29, 4, '2026-12-03', 739.179993, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (30, 4, '2026-12-04', 728.080017, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (5, 1, '2026-12-07', 349.459991, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (6, 1, '2026-12-08', 354.049988, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (7, 1, '2026-12-09', 352.269989, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (8, 1, '2026-12-10', 341.429993, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (9, 1, '2026-12-11', 338.649994, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (14, 2, '2026-12-07', 339.200012, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (15, 2, '2026-12-08', 349.399994, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (1, 1, '2026-12-01', 351.190002, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (2, 1, '2026-12-02', 350.950012, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (16, 2, '2026-12-09', 347.600006, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (17, 2, '2026-12-10', 349.399994, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (18, 2, '2026-12-11', 347.200012, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (23, 3, '2026-12-07', 189.220001, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (24, 3, '2026-12-08', 190.940002, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (733, 3, '2026-12-09', 193.220001, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (25, 3, '2026-12-10', 186.600006, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (26, 3, '2026-12-11', 183.119995, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (31, 4, '2026-12-07', 718.796509, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (32, 4, '2026-12-08', 722.006042, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (33, 4, '2026-12-09', 722.394775, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (34, 4, '2026-12-10', 701.213806, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (35, 4, '2026-12-11', 702.997986, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (3, 1, '2026-12-03', 346.850006, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (4, 1, '2026-12-04', 345.869995, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (10, 2, '2026-12-01', 350.000000, 'yfinance');
INSERT INTO public.prices (id, instrument_id, price_date, close_i, source) VALUES (11, 2, '2026-12-02', 345.000000, 'yfinance');


--
-- Data for Name: transactions; Type: TABLE DATA; Schema: public; Owner: portfolio
--

INSERT INTO public.transactions (id, instrument_id, trade_date, side, quantity, price, fee) VALUES (3, 4, '2026-12-03', 'BUY', 5.000000, 739.179993, 1.000000);
INSERT INTO public.transactions (id, instrument_id, trade_date, side, quantity, price, fee) VALUES (4, 1, '2026-12-07', 'BUY', 5.000000, 349.459991, 1.000000);
INSERT INTO public.transactions (id, instrument_id, trade_date, side, quantity, price, fee) VALUES (6, 1, '2026-12-10', 'SELL', 6.000000, 341.429993, 1.000000);
INSERT INTO public.transactions (id, instrument_id, trade_date, side, quantity, price, fee) VALUES (7, 2, '2026-12-11', 'SELL', 40.000000, 347.200012, 15.000000);
INSERT INTO public.transactions (id, instrument_id, trade_date, side, quantity, price, fee) VALUES (5, 3, '2026-12-08', 'BUY', 8.000000, 190.940002, 2.000000);
INSERT INTO public.transactions (id, instrument_id, trade_date, side, quantity, price, fee) VALUES (1, 1, '2026-12-01', 'BUY', 10.000000, 351.190002, 1.000000);
INSERT INTO public.transactions (id, instrument_id, trade_date, side, quantity, price, fee) VALUES (2, 2, '2026-12-02', 'BUY', 100.000000, 345.000000, 20.000000);


--
-- Name: fx_rates_id_seq; Type: SEQUENCE SET; Schema: public; Owner: portfolio
--

SELECT pg_catalog.setval('public.fx_rates_id_seq', 370, true);


--
-- Name: instruments_id_seq; Type: SEQUENCE SET; Schema: public; Owner: portfolio
--

SELECT pg_catalog.setval('public.instruments_id_seq', 4, true);


--
-- Name: prices_id_seq; Type: SEQUENCE SET; Schema: public; Owner: portfolio
--

SELECT pg_catalog.setval('public.prices_id_seq', 760, true);


--
-- Name: transactions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: portfolio
--

SELECT pg_catalog.setval('public.transactions_id_seq', 10, true);


--
-- PostgreSQL database dump complete
--

\unrestrict vPDCycRtBaaagiZA4xHDSmL8RzxLIoWsJ0LHHPToifUCJw1r4j6UoqTCeMCBGpG


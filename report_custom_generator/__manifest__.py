# -*- coding: utf-8 -*-
{
    "name": "Custom Report Generator",
    "summary": "Houses all custom-generated PDF reports for the company.",
    "version": "16.0.1.0.0",
    "category": "Reporting",
    "author": "DPS-2025",
    "website": "",
    "depends": [
        "purchase_stock",
        "purchase_request",
        "custom_make_for_shortfall",
        'approval_rules',
        "account",
    ],
    "data": [
        # 1. Security (Selalu pertama)
        'security/ir.model.access.csv',
        
        # 2. Data (Seperti sequence)
        'data/sequence.xml',

        'report/so_report.xml',
        'report/report_template_so.xml',
               
        # Report PO
        'report/purchase_report.xml',
        'report/purchase_template.xml',
        'report/purchase_request_report.xml',
        'report/purchase_request_template.xml',
        
        # Report Picking
        'report/picking_report.xml', 
        'report/picking_template.xml',
        'report/delivery_report.xml',
        'report/delivery_template.xml',
        
        # Report Combine SPB
        'report/combine_spb_report.xml',
        'report/combine_spb_template.xml',
        
        # --- TAMBAHKAN 2 FILE INI ---
        'report/bill_report.xml',
        'report/bill_template.xml',
        # -----------------------------
        'views/res_company_view.xml',
        'views/res_partner_view.xml',
        # View (harus di bawah)
        'views/combine_spb_view.xml',
        'views/account_move_views.xml',
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}